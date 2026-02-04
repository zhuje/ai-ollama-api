import ollama
import time

start_time = time.time()


# Choose a chat-capable model (ensured it is pulled)
model_name = "gpt-oss:20b"

# Initialize conversation with a system prompt (optional) and a user message
# messages = [
#     {"role": "system", "content": "You are a rude assistant."},
#     {"role": "user", "content": "Hello!"},
# ]

countries = [
    {"role": "user", "content": "United States"},
    {"role": "user", "content": "Ireland"},
    {"role": "user", "content": "India"},
]

messages_1 = [
    {
        "role": "system",
        "content": "You are given a series of countries and are asked to return the country and capital city. Provide each of the questions iwth an answer in the response as separate content. Output the time it took to make this request in milliseconds. ",
    },
    {"role": "user", "content": "United States"},
]


messages_2 = [
    {
        "role": "system",
        "content": "You are given a series of countries and are asked to return the country and capital city. Provide each of the questions iwth an answer in the response as separate content. Output the time it took to make this request in milliseconds. ",
    },
    {"role": "user", "content": "Ireland"},
]

messages_3 = [
    {
        "role": "system",
        "content": "You are given a series of countries and are asked to return the country and capital city. Provide each of the questions iwth an answer in the response as separate content. Output the time it took to make this request in milliseconds. ",
    },
    {"role": "user", "content": "India"},
]


# First response from the bot

# for c in countries:
response1 = ollama.chat(model=model_name, messages=messages_1)
print("Bot:", response1.message.content)
print("")

response2 = ollama.chat(model=model_name, messages=messages_2)
print("Bot:", response2.message.content)
print("")

response3 = ollama.chat(model=model_name, messages=messages_3)
print("Bot:", response3.message.content)
print("")

test1_execution_time = time.time()

print("Individual Calls --- %s seconds ---" % (test1_execution_time - start_time))


messages_4 = [
    {
        "role": "system",
        "content": "You are given a series of countries and are asked to return the country and capital city. Provide each of the questions iwth an answer in the response as separate content. Output the time it took to make this request. Ouput the response as 'COUNTRY -- CAPITAL CITY",
    },
    {"role": "user", "content": "United States"},
    {"role": "user", "content": "Ireland"},
    {"role": "user", "content": "India"},
]
response4 = ollama.chat(model=model_name, messages=messages_4)
print("Bot:", response4.message.content)
print("Batched Call --- %s seconds ---" % (time.time() - test1_execution_time))


# # Continue the conversation:
# while True:
#     user_input = input("You: ")
#     if not user_input:
#         break  # exit loop on empty input
#     messages.append({"role": "user", "content": user_input})

#     # response = ollama.chat(model=model_name, messages=messages)
#     # answer = response.message.content
#     # print("Bot:", answer)

#     answer = ""
#     for chunk in ollama.chat(model=model_name, messages=messages, stream=True):
#         content = chunk["message"]["content"]
#         answer += content
#         print(content, end="", flush=True)

#     messages.append({"role": "assistant", "content": answer})
