import requests
import time

def ask_local_ai(prompt):
    resp = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "qwen2.5:7b", "prompt": prompt, "stream": True}
    )
    return resp.json()["response"]

while True:
    you = input("\n你：")
    if you in ["退出", "quit", "q"]:
        break
    print("AI：", end="", flush=True)
    answer = ask_local_ai(you)
    print(answer)