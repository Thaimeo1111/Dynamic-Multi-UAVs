"""Genetic Algorithm (GA) Optimizer for Dynamic Multi-UAV Task Scheduling and Routing."""
from copy import deepcopy
import random
from .baseline_planner import compatible
from .dynamic_layer import distance


def decode_snapshot(snapshot, priorities, config):
    time_now = float(snapshot["time"])
    tasks = deepcopy(snapshot["tasks"])
    uavs = deepcopy(snapshot["uavs"])
    deadline_mode = config.get("deadline_mode", "start")
    records = []

    candidates = [
        t for t in tasks if t["status"] == "pending" and t["release_time"] <= time_now
    ]
    candidates.sort(key=lambda t: (
        0 if t["task_type"] == "emergency" else 1,
        priorities.get(t["task_id"], 0.0),
        t["due_time"],
        t["task_id"]
    ))

    total_dist = 0.0
    unassigned_count = 0
    tardiness_penalty = 0.0

    for task in candidates:
        eligible = [
            u for u in uavs
            if compatible(u, task) and u["available_at"] <= time_now and task["quantity"] <= u["capacity"]
        ]
        if not eligible:
            unassigned_count += 1
            records.append({
                "time": time_now, "task_id": task["task_id"],
                "task_type": task["task_type"], "assigned_uav_id": "",
                "status": "unassigned_no_eligible_uav", "distance": "",
                "estimated_arrival": "", "estimated_service_start": "",
                "estimated_completion": ""
            })
            continue

        eligible.sort(key=lambda u: (distance(u, task), u["uav_id"]))
        uav = eligible[0]
        dist = distance(uav, task)
        speed = max(float(uav["speed"]), 1e-9)
        travel_time = dist / speed
        arrival = time_now + travel_time
        service_start = max(arrival, task["ready_time"])
        completion = service_start + task["service_time"]
        deadline_ok = service_start <= task["due_time"] if deadline_mode == "start" else completion <= task["due_time"]
        travel_ok = travel_time <= float(uav["max_travel_time"])

        if not deadline_ok or not travel_ok:
            unassigned_count += 1
            tardiness_penalty += max(0.0, service_start - task["due_time"])
            records.append({
                "time": time_now, "task_id": task["task_id"],
                "task_type": task["task_type"], "assigned_uav_id": "",
                "status": "unassigned_infeasible_time", "distance": round(dist, 4),
                "estimated_arrival": round(arrival, 4),
                "estimated_service_start": round(service_start, 4),
                "estimated_completion": round(completion, 4)
            })
        else:
            total_dist += dist
            uav["available_at"] = completion
            uav["x"], uav["y"] = task["x"], task["y"]
            uav["distance_travelled"] += dist
            uav["busy_time"] += travel_time + task["service_time"]
            records.append({
                "time": time_now, "task_id": task["task_id"],
                "task_type": task["task_type"], "assigned_uav_id": uav["uav_id"],
                "status": "assigned_ga", "distance": round(dist, 4),
                "estimated_arrival": round(arrival, 4),
                "estimated_service_start": round(service_start, 4),
                "estimated_completion": round(completion, 4)
            })

    fitness = total_dist + (unassigned_count * 1000.0) + (tardiness_penalty * 10.0)
    return fitness, records


def evaluate_chromosome(snapshot_list, priorities, config):
    total_fitness = 0.0
    all_records = []
    for snap in snapshot_list:
        fit, recs = decode_snapshot(snap, priorities, config)
        total_fitness += fit
        all_records.extend(recs)
    return total_fitness, all_records


def run_genetic_algorithm(snapshots, config, generations=10, population_size=20, seed=42):
    rng = random.Random(seed)
    task_ids = list({t["task_id"] for snap in snapshots for t in snap["tasks"]})
    if not task_ids:
        return {}, 0.0, []

    population = [{tid: rng.uniform(0.0, 1.0) for tid in task_ids} for _ in range(population_size)]
    best_ind, best_fitness, best_records = None, float("inf"), []

    for _ in range(generations):
        scored = []
        for ind in population:
            fit, recs = evaluate_chromosome(snapshots, ind, config)
            scored.append((fit, ind, recs))
            if fit < best_fitness:
                best_fitness, best_ind, best_records = fit, deepcopy(ind), recs

        scored.sort(key=lambda x: x[0])
        next_gen = [ind for _, ind, _ in scored[:max(1, population_size // 5)]]

        while len(next_gen) < population_size:
            p1 = min(rng.sample(scored, min(3, len(scored))), key=lambda x: x[0])[1]
            p2 = min(rng.sample(scored, min(3, len(scored))), key=lambda x: x[0])[1]
            child = {tid: (p1[tid] if rng.random() < 0.5 else p2[tid]) for tid in task_ids}
            for tid in task_ids:
                if rng.random() < 0.15:
                    child[tid] = rng.uniform(0.0, 1.0)
            next_gen.append(child)
        population = next_gen

    return best_ind, best_fitness, best_records
