import asyncio
from adgenius.agents.base import BaseAgent
from adgenius.models import RootCauseResult, CreativeBrief

class CreativeStrategyAgent(BaseAgent):
    def __init__(self, bus):
        super().__init__("CreativeStrategyAgent", bus)

    async def run(self):
        self.logger.info("CreativeStrategyAgent 启动")
        while True:
            messages = await self.bus.consume("root_cause_results", "cs", "cs1")
            if not messages:
                await asyncio.sleep(0.5)
                continue
            for stream, msgs in messages:
                for msg_id, data in msgs:
                    rc = RootCauseResult(**data)
                    brief = self.generate_brief(rc)
                    await self.bus.publish("creative_briefs", brief.dict())
            await asyncio.sleep(0.5)

    def generate_brief(self, rc: RootCauseResult) -> CreativeBrief:
        return CreativeBrief(
            original_creative_id=rc.task_id.split("_")[1] if "_" in rc.task_id else "unknown",
            new_approach="将前3秒的硬促销改为产品使用场景+真实用户证言",
            target_audience="iOS, 女性, 25-30岁",
            required_formats=["竖版9:16", "横版16:9"]
        )
