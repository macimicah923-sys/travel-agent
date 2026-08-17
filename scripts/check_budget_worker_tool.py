import asyncio

from travel_agent.agents.tools.worker_tools import call_budget_agent


async def main() -> None:
    result = await call_budget_agent.ainvoke(
        {
            "message": "两个人去广州旅行5天,总预算2000元,请分析预算.",
        }
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
