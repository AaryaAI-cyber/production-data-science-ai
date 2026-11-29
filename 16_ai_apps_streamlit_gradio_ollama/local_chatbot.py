
import ollama, gradio as gr
def chat(message, history):
    msgs = [{"role": r["role"], "content": r["content"]} for r in history] + [{"role": "user", "content": message}]
    return ollama.chat(model="llama3.2", messages=msgs)["message"]["content"]
gr.ChatInterface(chat, type="messages", title="My Local AI Chatbot").launch()
