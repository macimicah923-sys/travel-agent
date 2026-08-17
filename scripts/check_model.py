from travel_agent.llm.factory import create_chat_model


def main() -> None:
    model = create_chat_model()

    response = model.invoke(
        [
            ("system","你是旅游规划平台的模型连接测试助手。"),
            ("human","请只回复：模型连接成功")
        ]
    )

    print(response.content)

if __name__ == "__main__":
    main()