from huggingface_hub import InferenceClient

def init():
    HF_TOKEN = "<insert your hugging face token here>. You can get it here: https://huggingface.co/settings/tokens"
    client = InferenceClient(token=HF_TOKEN, model="meta-llama/Llama-4-Scout-17B-16E-Instruct")
    return client

def chat(client: InferenceClient, content: str):
    output = client.chat.completions.create(
        messages=[
            {"role": "user", "content": content},
        ],
        stream=False,
        max_tokens=20
    )
    return output

if __name__ == "__main__":
    client = init()
    while True:
        prompt = input()
        print(chat(client, prompt))





