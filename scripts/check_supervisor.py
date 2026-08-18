import asyncio

from travel_agent.agents.supervisor import create_supervisor_agent


async def main() -> None:
    supervisor = create_supervisor_agent()

    result = await supervisor.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": ("我和我两个朋友去广州玩两天,总预算2000元,请帮我们分析预算"),
                }
            ]
        }
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
