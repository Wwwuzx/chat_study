import os
from dashscope import Generation
from dotenv import load_dotenv

load_dotenv()

def chat_with_qwen(messages):
    responses = Generation.call(
        model="qwen3-max",
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        messages=messages,
        stream=True,
        result_format="message"
    )
    for response in responses:
        if response.output and response.output.choices:
            yield  response.output.choices[0].message.content