import asyncio
import logging
from adgenius.message_bus import MessageBus
from adgenius.agents.diagnostic import DiagnosticAgent
from adgenius.agents.root_cause import RootCauseAgent
from adgenius.agents.strategy import CreativeStrategyAgent
from adgenius.agents.multimodal_gen import MultimodalGenAgent
from adgenius.agents.ab_test import ABTestAgent

async def main():
    logging.basicConfig(level=logging.INFO)
    bus = MessageBus()
    agents = [
        DiagnosticAgent(bus),
        RootCauseAgent(bus),
        CreativeStrategyAgent(bus),
        MultimodalGenAgent(bus),
        ABTestAgent(bus),
    ]
    tasks = [asyncio.create_task(agent.run()) for agent in agents]
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())
