from langchain.chat_models import init_chat_model
from langchain_core.tools import tool


def get_weather(city):
    return f"It is always sunny in {city}!"

model = init_chat_model("qwen2.5:3b", model_provider="ollama")
model = model.bind_tools([get_weather])

response = model.invoke("how is the weather like in tokyo")
print(response.content)
for tool_call in response.tool_calls:
    print(f"Tools: {tool_call}")
print()


# response = model.invoke("hello")
# print(response.content)

# for chunk in model.stream("hello"):
#     print(chunk.text, end="", flush=True)
# print()