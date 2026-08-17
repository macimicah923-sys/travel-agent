from travel_agent.agents.workers.budget_agent import create_budget_agent


def main() -> None:
    agent = create_budget_agent()

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "两个人去广州旅行5天,总预算2000元,请分析预算.",
                }
            ]
        }
    )

    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
