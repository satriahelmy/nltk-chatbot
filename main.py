import nltk
from nltk.chat.util import Chat, reflections

patterns = [
    [
        r"my name is (.*)",
        ["Hello %1, How are you today ?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello","Hey there"]
    ]
]

chatbot = Chat(patterns,reflections)

def main():
    print("Hello! I'm simple chatbot. You can start chatting. Type 'quit' to exit")
    while True:
        user_input = input("You: ")
        response = chatbot.respond(user_input)
        print("Bot: ", response)
        if user_input.lower() == 'quit':
            break

if __name__ == "__main__":
    main()