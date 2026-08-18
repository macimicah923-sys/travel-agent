from langchain.agents import create_agent

from travel_agent.agents.tools.worker_tools import WORKER_TOOLS
from travel_agent.llm.factory import create_chat_model

SUPERVISOR_PROMPT = """
你是旅游规划平台的任务调度者。

要求：
1. 分析用户需要完成什么任务。
2. 预算相关问题必须调用 call_budget_agent。
3. 不要自己计算预算。
4. 将小Agent的结果整理后回复用户。
5. 使用中文回答。
"""


def create_supervisor_agent():
    model = create_chat_model()

    return create_agent(
        model=model,
        tools=WORKER_TOOLS,
        system_prompt=SUPERVISOR_PROMPT,
        name="supervisor_agent",
    )
