import gradio as gr
from openai import OpenAI
import json

from config import *
from rag import retrieve_context
from prompts import SYSTEM_PROMPT
from tools.tools_schema import tools
from tools.record_user import record_user_details
from tools.record_unknown import record_unknown_question
import os

api_key = OPENAI_API_KEY
if not api_key:
    api_key = "dummy_key_for_startup"

client = OpenAI(api_key=api_key)


def handle_tool_calls(tool_calls):

    results = []

    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        if tool_name == "record_user_details":
            result = record_user_details(**args)

        elif tool_name == "record_unknown_question":
            result = record_unknown_question(**args)

        else:
            result = {}

        results.append({
            "role": "tool",
            "content": json.dumps(result),
            "tool_call_id": tool_call.id
        })

    return results


def chat(message, history):

    context = retrieve_context(message)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": f"Relevant information:\n{context}"}
    ]

    for item in history:
        if isinstance(item, (list, tuple)):
            messages.append({"role": "user", "content": item[0]})
            if item[1]:
                messages.append({"role": "assistant", "content": item[1]})
        elif isinstance(item, dict):
            messages.append(item)

    if isinstance(message, dict) and "text" in message:
        msg_text = message["text"]
    elif isinstance(message, dict) and "content" in message:
        msg_text = message["content"]
    else:
        msg_text = str(message)

    messages.append({"role": "user", "content": msg_text})

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        tools=tools
    )

    if response.choices[0].message.tool_calls:
        messages.append(response.choices[0].message)
        
        tool_results = handle_tool_calls(response.choices[0].message.tool_calls)
        messages.extend(tool_results)
        
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=messages,
            tools=tools
        )

    return response.choices[0].message.content


demo = gr.ChatInterface(chat)

if __name__ == "__main__":
    demo.launch()