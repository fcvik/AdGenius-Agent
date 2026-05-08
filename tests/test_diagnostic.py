import unittest
from adgenius.models import CreativeMetrics
from adgenius.agents.diagnostic import DiagnosticAgent
from config.settings import CTR_THRESHOLD

class TestDiagnostic(unittest.TestCase):
    def test_low_ctr_triggers_task(self):
        agent = DiagnosticAgent(None)
        m = CreativeMetrics(
            creative_id="test", ctr=0.01, cvr=0.03, play_rate_3s=0.5,
            spend=100, impressions=1000, clicks=10,
            device="iOS", audience_gender="female", audience_age_range="25-30"
        )
        task = agent.check_thresholds(m)
        self.assertIsNotNone(task)
        self.assertEqual(task.trigger_metric, "ctr")

    def test_normal_metrics_no_task(self):
        agent = DiagnosticAgent(None)
        m = CreativeMetrics(
            creative_id="test", ctr=0.03, cvr=0.05, play_rate_3s=0.6,
            spend=100, impressions=1000, clicks=30,
            device="iOS", audience_gender="male", audience_age_range="18-24"
        )
        self.assertIsNone(agent.check_thresholds(m))

if __name__ == "__main__":
    unittest.main()
