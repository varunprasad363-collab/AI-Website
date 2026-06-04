from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY_HERE"
)

print("Chatbot started. Type exit to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":

        print("Goodbye")

        break

    response = client.chat.completions.create(

        model="gpt-3.5-turbo",

        messages=[

            {"role": "system", "content": "You are a helpful assistant."},

            {"role": "user", "content": user_input}
        ]
    )

    print("AI:", response.choices[0].message.content)