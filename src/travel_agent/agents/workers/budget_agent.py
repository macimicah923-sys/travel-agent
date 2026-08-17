from langchain.agents import create_agent

from travel_agent.agents.tools.budget_tools import calculate_travel_budget
from travel_agent.llm.factory import create_chat_model

BUDGET_AGENT_PROMPT = """
你是旅游平台的预算规划专家。

你的职责:
1. 根据总预算、出行人数和旅行天数分析预算。
2. 涉及计算时,必须调用 calculate_travel_budget 工具。
3. 不要自己心算,不要编造工具没有提供的数据。
4. 使用简洁中文说明结果并给出预算建议。
"""


def create_budget_agent():
    model = create_chat_model()

    return create_agent(
        model=model,
        tools=[calculate_travel_budget],
        system_prompt=BUDGET_AGENT_PROMPT,
        name="budget_agent",
    )
