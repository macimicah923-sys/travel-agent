from langchain_core.tools import tool

from travel_agent.agents.workers.budget_agent import create_budget_agent

_budget_agent = None


def get_budget_agent():
    global _budget_agent

    if _budget_agent is None:
        _budget_agent = create_budget_agent()

    return _budget_agent


@tool()
async def call_budget_agent(message: str) -> str:
    """调用预算规划Agent,
    分析旅行预算并给出预算建议。"""

    agent = get_budget_agent()

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message,
                }
            ]
        }
    )

    return str(result["messages"][-1].content)


WORKER_TOOLS = [
    call_budget_agent,
]
