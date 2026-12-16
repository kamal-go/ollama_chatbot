import ollama
MODEL_NAME = "qwen2.5:1.5b"

def ask_llm(question:str):

    response = ollama.chat(
        model = MODEL_NAME,
        messages=[
            {
                "role" : "user",
                "content": question
            }
        ]
    )
    return response ["message"] ["content"]