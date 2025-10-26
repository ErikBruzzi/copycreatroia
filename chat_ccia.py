import requests

url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": "sk-8b4f519bc46a42389e41e5172f52532b",
    "Content-Type": "application/json"
}
data = {
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "Você é um assistente útil."},
        {"role": "user", "content": "Olá, como você pode me ajudar?"}
    ]
}

response = requests.post(url, headers=headers, json=data)
print(response.json())
