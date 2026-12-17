import unittest
from solomon_dynamic.ga_optimizer import run_genetic_algorithm


class GATests(unittest.TestCase):
    def test_ga_optimizer_dummy(self):
        config = {
            "snapshot_interval": 100,
            "simulation_start": 0,
            "simulation_end": 200,
            "deadline_mode": "start"
        }
        snapshots = [
            {
                "time": 0.0,
                "tasks": [
                    {
                        "task_id": "T1",
                        "task_type": "delivery",
                        "release_time": 0.0,
                        "ready_time": 0.0,
                        "due_time": 500.0,
                        "quantity": 10.0,
                        "service_time": 30.0,
                        "status": "pending",
                        "x": 10.0,
                        "y": 10.0,
                        "required_capabilities": ["payload"]
                    }
                ],
                "uavs": [
                    {
                        "uav_id": "U001",
                        "capabilities": ["payload"],
                        "x": 0.0,
                        "y": 0.0,
                        "speed": 1.0,
                        "capacity": 100.0,
                        "max_travel_time": 1000.0,
                        "available_at": 0.0,
                        "distance_travelled": 0.0,
                        "busy_time": 0.0
                    }
                ]
            }
        ]
        best_ind, best_fit, best_recs = run_genetic_algorithm(snapshots, config, generations=2, population_size=5)
        self.assertIsNotNone(best_ind)
        self.assertIsInstance(best_fit, float)
        self.assertGreaterEqual(len(best_recs), 1)


if __name__ == "__main__":
    unittest.main()
