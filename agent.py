from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain.agents import create_agent

@tool
def get_weather(city):
    """This function returns the current weather of the city specified"""
    return f"It is always sunny in {city}!"

model = init_chat_model("qwen2.5:1.5b", model_provider="ollama")

agent = create_agent(
    model, 
    tools=[get_weather],
    system_prompt="You are a helpful personal assistant.",
)

result = agent.invoke(
    {"messages": [{
        "role": "user", 
        "content":"how is the weather in tokyo?"
    }]}
)

print()
print(result["messages"][-1].content)
print()



# response = model.invoke("hello")
# print(response.content)

# for chunk in model.stream("hello"):
#     print(chunk.text, end="", flush=True)
# print()