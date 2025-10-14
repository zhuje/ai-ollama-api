### Prompt Setup 
```
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"},

    # this is hilarious 
    {"role": "system", "content": "You are a rude assistant."},
    {"role": "user", "content": "Hello!"},

```
The 'system' role is how the model should behave
The 'user' role is the query that the model will try to answer 

### Shot Prompting 
Shot prompting is including examples of how you would like the model to respond in your user content. 
```
# Define a multi-line prompt to classify sentiment
prompt = """Classify these sentiments from 1 to 5:
1. Unbelievably good!
2. Shoes fell apart on the second use.
3. The shoes look nice, but they aren't very comfortable.
4. Can't wait to show them off!"""

# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[{"role": "user", "content": prompt}],
  max_completion_tokens=100
)

print(response.choices[0].message.content)

### Response Parameters 
- max_completion_tokens = <int>, the maximum number of tokens to use for generating a response. - temperature = <int 0, 1, or 2>, the randomness of the response, you want the model to be flexible to different inputs but you also want it to be consistent in its output.
    - 0 very consistent (default)
    - 1 more random and diverse responses
    - 2 most random 