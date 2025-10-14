import ollama

model_name = "granite3.3:2b"

conversation = [
    {
        "role": "system",
        "content": "You're an expert travel guide for Paris that has knowledge of popular tourist destinations. You will be a chatbot for a tourism agency.",
    }
]


def fetch_response(question: str, is_intro: bool):
    content = ""

    conversation.append({"role": "user", "content": question})
    stream = ollama.chat(model=model_name, messages=conversation, stream=True)

    for chunk in stream:
        chunk_msg = chunk["message"]["content"]
        print(chunk_msg, end="", flush=True)
        content += chunk_msg

    print("\n")
    conversation.append({"role": "assistant", "content": content})


def introduction():
    fetch_response("Introduce yourself.", True)


def main():
    introduction()

    while True:
        user_input = input(">>>  ")
        if user_input == "/exit":
            break
        if not user_input:
            continue
    fetch_response(user_input, False)


if __name__ == "__main__":
    main()  # This line explicitly calls the main() function
