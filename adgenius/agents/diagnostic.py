import asyncio
from datetime import datetime
from adgenius.agents.base import BaseAgent
from adgenius.models import CreativeMetrics, OptimizationTask
from utils.ad_platform_mock import fetch_realtime_metrics
from config.settings import CTR_THRESHOLD, PLAY_RATE_3S_THRESHOLD, DIAGNOSTIC_INTERVAL

class DiagnosticAgent(BaseAgent):
    def __init__(self, bus):
        super().__init__("DiagnosticAgent", bus)

    async def run(self):
        self.logger.info("DiagnosticAgent 启动")
        while True:
            try:
                metrics_list = await fetch_realtime_metrics()
                for metrics in metrics_list:
                    task = self.check_thresholds(metrics)
                    if task:
                        await self.bus.publish("optimization_tasks", task.dict())
                        self.logger.info(f"触发优化任务: {task.creative_id}")
            except Exception as e:
                self.logger.error(f"诊断循环出错: {e}")
            await asyncio.sleep(DIAGNOSTIC_INTERVAL)

    def check_thresholds(self, m: CreativeMetrics) -> OptimizationTask | None:
        if m.ctr < CTR_THRESHOLD:
            return OptimizationTask(
                task_id=f"opt_{m.creative_id}_{int(datetime.now().timestamp())}",
                creative_id=m.creative_id,
                account_id="acc_mock",
                trigger_metric="ctr",
                current_value=m.ctr,
                threshold=CTR_THRESHOLD,
                timestamp=datetime.now()
            )
        if m.play_rate_3s < PLAY_RATE_3S_THRESHOLD:
            return OptimizationTask(
                task_id=f"opt_{m.creative_id}_{int(datetime.now().timestamp())}",
                creative_id=m.creative_id,
                account_id="acc_mock",
                trigger_metric="play_rate_3s",
                current_value=m.play_rate_3s,
                threshold=PLAY_RATE_3S_THRESHOLD,
                timestamp=datetime.now()
            )
        return None
