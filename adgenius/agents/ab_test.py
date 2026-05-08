import asyncio
from adgenius.agents.base import BaseAgent
from adgenius.models import GeneratedCreative, ABTestResult

class ABTestAgent(BaseAgent):
    def __init__(self, bus):
        super().__init__("ABTestAgent", bus)

    async def run(self):
        self.logger.info("ABTestAgent 启动")
        while True:
            messages = await self.bus.consume("generated_creatives", "ab", "ab1")
            if not messages:
                await asyncio.sleep(0.5)
                continue
            for stream, msgs in messages:
                for msg_id, data in msgs:
                    gen = GeneratedCreative(**data)
                    result = self.evaluate(gen)
                    await self.bus.publish("ab_test_results", result.dict())
            await asyncio.sleep(0.5)

    def evaluate(self, gen: GeneratedCreative) -> ABTestResult:
        return ABTestResult(
            winner_creative_id=gen.brief.original_creative_id + "_v2",
            significant=True,
            lift=0.12
        )
