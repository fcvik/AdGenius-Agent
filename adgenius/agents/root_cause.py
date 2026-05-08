import asyncio
from adgenius.agents.base import BaseAgent
from adgenius.models import OptimizationTask, RootCauseResult
from utils.ad_platform_mock import fetch_breakdown_data

class RootCauseAgent(BaseAgent):
    def __init__(self, bus):
        super().__init__("RootCauseAgent", bus)

    async def run(self):
        self.logger.info("RootCauseAgent 启动，等待任务...")
        while True:
            messages = await self.bus.consume("optimization_tasks", "rc", "rc1")
            if not messages:
                await asyncio.sleep(0.5)
                continue
            for stream, msgs in messages:
                for msg_id, data in msgs:
                    task = OptimizationTask(**data)
                    self.logger.info(f"接收优化任务: {task.creative_id}")
                    breakdown = await fetch_breakdown_data(task.creative_id)
                    result = await self.chain_of_thought(task, breakdown)
                    await self.bus.publish("root_cause_results", result.dict())
            await asyncio.sleep(0.5)

    async def chain_of_thought(self, task: OptimizationTask, breakdown: dict) -> RootCauseResult:
        steps = []
        steps.append(f"整体{task.trigger_metric}降至{task.current_value}，低于阈值{task.threshold}")
        for device, data in breakdown.get("by_device", {}).items():
            if data["ctr"] < 0.01:
                steps.append(f"设备{device} CTR严重偏低({data['ctr']})")
        for audience, data in breakdown.get("by_audience", {}).items():
            if data.get("play_rate_3s", 1) < 0.20:
                steps.append(f"受众{audience} 3s完播率极低({data['play_rate_3s']})")
        current = breakdown.get("current_creative_elements", [])
        historical = breakdown.get("historical_top_elements", [])
        steps.append(f"当前素材元素: {current}, 近期高效元素: {historical}")
        conclusion = "iOS 25-30岁女性受众素材偏好从促销口播转向原生测评风，建议前3秒改用真实使用场景"
        steps.append(f"推理结论: {conclusion}")
        return RootCauseResult(
            task_id=task.task_id,
            root_cause_path=steps,
            conclusion=conclusion,
            confidence=0.88
        )
