from types import SimpleNamespace


from travel_agent.agents.tools import worker_tools


class FakeBudgetAgent:
    async def ainvoke(self, state):
        assert state == {
            "messages": [
                {
                    "role": "user",
                    "content": "测试预算",
                }
            ]
        }

        return {"messages": [SimpleNamespace(content="预算分析完成")]}


async def test_call_budget_agent(monkeypatch) -> None:
    monkeypatch.setattr(worker_tools, "get_budget_agent", lambda: FakeBudgetAgent())

    result = await worker_tools.call_budget_agent.ainvoke({"message": "测试预算"})

    assert result == "预算分析完成"
