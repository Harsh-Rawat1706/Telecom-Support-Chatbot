import streamlit as st
import re
import random
import pandas as pd

# -------------------------------
# Telecom Chatbot Class
# -------------------------------
class TelecomChatbot:
    def __init__(self):
        self.exit_commands = ["exit", "quit", "close", "stop", "goodbye", "bye"]
        self.intents = {
            "greeting": ["hello", "hi", "hey", "howdy", "good morning", "good afternoon", "good evening"],
            "goodbye": ["bye", "goodbye", "see you later", "take care", "exit"],
            "help": ["help", "support", "assist"],
            "network_issue": ["network", "signal", "coverage", "outage"],
            "billing_issue": ["bill", "billing", "payment", "overcharge"],
            "internet_issue": ["internet", "connection", "speed", "outage"],
            "plans_upgrade": ["plans", "packages", "offers", "subscription", "upgrade"],
            "complaint": ["complaint", "issue", "problem"]
        }

    def get_response(self, message):
        message = message.lower()
        for intent, pattern in self.intents.items():
            if re.search(r'\b(' + '|'.join(pattern) + r')\b', message):
                return self.respond_to_intent(intent), intent
        return random.choice([
            "🤖 I'm not sure how to help with that. Can you please rephrase?",
            "🤖 I didn't understand that. Can you ask something else?",
            "🤖 Sorry, I am still learning. Could you rephrase?"
        ]), "unknown"

    def respond_to_intent(self, intent):
        responses = {
            "greeting": ["Hello! How can I assist you today? 😊", "Hey! Need help with billing, internet or something else?"],
            "goodbye": ["Goodbye! Have a great day! 😊", "See you later! Take care!"],
            "help": ["Sure! What do you need help with?", "I'm here to assist you. What can I do for you?"],
            "network_issue": ["📡 Please check your device settings or try restarting your device.",
                              "📡 You can also check our network status page for updates."],
            "billing_issue": ["💳 Please provide your account number or billing details for assistance.",
                              "💳 You can also check your billing history in our app."],
            "internet_issue": ["🌐 Please check your router or modem settings.",
                               "🌐 You can also try resetting your internet connection."],
            "plans_upgrade": ["📱 You can check our latest plans and offers on our website.",
                              "📱 Feel free to ask about specific plans or features."],
            "complaint": ["⚠️ Please provide details about your complaint.",
                          "⚠️ You can also contact our customer support for immediate assistance."]
        }
        return random.choice(responses[intent])


# -------------------------------
# Streamlit App
# -------------------------------
st.set_page_config(page_title="Telecom Chatbot", page_icon="📱", layout="wide")
st.title("📱 Telecom Customer Support Chatbot 🤖")


# Initialize chatbot & session
bot = TelecomChatbot()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "intent_counts" not in st.session_state:
    st.session_state.intent_counts = {}

# Chat input
if user_input := st.chat_input("Type your message here..."):
    response, intent = bot.get_response(user_input)

    # Track history
    st.session_state.messages.append(("user", user_input))
    st.session_state.messages.append(("bot", response))

    # Track intent analytics
    if intent not in st.session_state.intent_counts:
        st.session_state.intent_counts[intent] = 0
    st.session_state.intent_counts[intent] += 1

# Display chat history
for role, text in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(text)

# Analytics Dashboard
st.divider()
st.subheader("📊 Chat Analytics")
if st.session_state.intent_counts:
    df = pd.DataFrame(list(st.session_state.intent_counts.items()), columns=["Intent", "Count"])
    st.bar_chart(df.set_index("Intent"))
else:
    st.info("No chat data yet. Start chatting to see analytics!")
