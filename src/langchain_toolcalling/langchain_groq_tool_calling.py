from datetime import datetime
from os import getenv

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage
import json

from langchain_toolcalling.customer_operations import (
    get_customer_data,
    save_customer_data,
    update_customer_data,
)


def main():
    """
    Main function to demonstrate the usage of the customer operations tools.
    """
    load_dotenv()

    llm = ChatGroq(
        model = getenv("MODEL_NAME"),
        api_key = getenv("GROQ_API_KEY"),
        base_url = getenv("GROQ_API_URL"),
        temperature = float(getenv("TEMPERATURE", "0")),
    )

    today = datetime.now().strftime("%Y-%m-%d %H:%M IST")

    agent = create_agent(
        model = llm,
        tools = [save_customer_data, update_customer_data, get_customer_data],
        name = "CustomerOperationsAgent",
        debug = False,  # turns off the big trace output
        system_prompt =
        (f"You are a helpful assistant for managing customer data. "
         f"Today's date is {today}. "
         "You can save, update, and retrieve customer data using the provided tools."
         ),
    )

    response_message = agent.invoke({
        "messages": [
            {
                "role":
                "user",
                "content":
                (Your-Prompt-here
                 ),
            },
        ]
    })
    for msg in response_message["messages"]:
        if isinstance(msg, ToolMessage):
            print(f"Tool: {msg.name}")
            try:
                data = json.loads(msg.content)
                for key, value in data.items():
                    print(f"  {key}: {value}")
            except (json.JSONDecodeError, TypeError, AttributeError):
                print(f"  Result: {msg.content}")


if __name__ == "__main__":
    main()
