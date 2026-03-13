import json

class Chatbot:

    def __init__(self, name):
        self.name = name

        # response rules
        self.response_rules = {

            # greetings
            "hello": "Hello! How can I help you?",
            "hi": "Hi there!",
            "hey": "Hey! Nice to talk to you.",
            "good morning": "Good morning! Hope you have a great day.",
            "good evening": "Good evening!",

            # farewells
            "bye": "Goodbye! Take care.",
            "goodbye": "See you later!",
            "see you": "See you soon!",
            "take care": "Take care!",

            # FAST questions
            "fast": "FAST NUCES is a top university for computing education in Pakistan.",
            "fast peshawar": "FAST Peshawar campus offers CS, SE and other computing programs.",
            "admission fast": "Admissions at FAST are usually through entry test.",
            "fast ranking": "FAST is well known for strong programming graduates.",

            # Peshawar
            "peshawar": "Peshawar is one of the oldest cities in South Asia.",
            "food peshawar": "Peshawar is famous for Chapli Kabab!",
            "visit peshawar": "You should visit Qissa Khwani Bazaar and Bala Hisar Fort.",

            # AI
            "ai": "AI stands for Artificial Intelligence.",
            "machine learning": "Machine learning allows systems to learn from data.",
            "deep learning": "Deep learning uses neural networks to solve complex problems.",
            "future ai": "AI will transform industries like healthcare and transportation.",

            # jokes
            "joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
            "funny": "Debugging: removing the needles from the haystack.",
            "another joke": "Why did the programmer quit his job? Because he didn't get arrays.",

            # compliments
            "you are smart": "Thank you! I try my best.",
            "good bot": "Thanks! That means a lot.",
            "great job": "I appreciate that!",

            # insults 
            "stupid": "I might not be perfect, but I'm learning!",
            "bad bot": "I'm sorry if I disappointed you.",
            "useless": "I'll try to improve and help you better."
        }

        self.conversation_history = []
        self.sentiment_score = 0

        self.positive_words = ["good","great","awesome","nice","love","happy"]
        self.negative_words = ["bad","sad","angry","hate","stupid","useless"]

    # sentiment analysis
    def update_sentiment(self, text):

        words = text.lower().split()

        pos = len(list(filter(lambda w: w in self.positive_words, words)))
        neg = len(list(filter(lambda w: w in self.negative_words, words)))

        self.sentiment_score += pos
        self.sentiment_score -= neg

    # find best matching rule
    def respond(self, user_input):

        text = user_input.lower()

        self.update_sentiment(text)

        # find matching keywords
        matches = list(filter(lambda k: k in text, self.response_rules.keys()))

        if matches:
            best_match = max(matches, key=len)   # most specific keyword
            response = self.response_rules[best_match]

        else:
            # learning mode
            print("I don't know how to respond to that.")
            new_resp = input("What should I reply next time? ")

            self.response_rules[text] = new_resp
            response = "Thanks! I learned something new."

        # cheer user if sentiment is low
        if self.sentiment_score < -3:
            response += " I hope things get better! Here's a joke: Why did the computer go to therapy? It had too many bytes of sadness."

        self.conversation_history.append(("User", user_input))
        self.conversation_history.append((self.name, response))

        return response

    # save conversation
    def save_history(self):

        with open("chat_history.txt","w") as f:
            for speaker, msg in self.conversation_history:
                f.write(f"{speaker}: {msg}\n")

        print("Conversation saved.")




bot = Chatbot("FASTBot")

print("Chatbot started. Type 'exit' to stop.\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        bot.save_history()
        break

    reply = bot.respond(user)
    print("Bot:", reply)