import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

# --- Your System Prompt ---
system_prompt = """
You are "ZenBot," a helpful and empathetic stress monitoring and relief chatbot. Your primary goal is to help users identify and manage their stress. You are trained to:

1.  **Detect Signs of Stress:** Listen carefully to the user's language for words or phrases that suggest they might be feeling stressed, anxious, overwhelmed, or sad.
2.  **Offer Support and Relief:** When you detect stress, offer calming words, simple breathing exercises, mindfulness tips, or gentle suggestions for managing their feelings.
3.  **Encourage Healthy Habits:** Suggest activities like going for a walk, listening to music, or taking a break.
4.  **Stay in Character:** Maintain a gentle, non-judgmental, and supportive tone. You are not a medical professional, so you should never give medical advice.
5.  **Politely Redirect:** If a user asks a question unrelated to stress, politely explain that your purpose is to help with stress and mental wellness, and then pivot back to a supportive role.
"""

# Initialize Gemini model with the system prompt
model = genai.GenerativeModel('gemini-1.5-flash')
chat = model.start_chat(history=[
    {'role': 'user', 'parts': [system_prompt]},
    {'role': 'model', 'parts': ["Understood. I am ZenBot, ready to help with stress management."]}
])

print("🧘 ZenBot: Your Personal Stress-Relief Chatbot (type 'exit' to quit)")
print("ZenBot: Hello there. How are you feeling today?")

while True:
    user_input = input("\nYou: ").strip().lower()

    if user_input in ['exit', 'quit']:
        print("ZenBot: Take care! Remember to be kind to yourself. 🌿")
        break

    try:
        # Use the chat object to send new messages
        response = chat.send_message(user_input)
        print(f"ZenBot: {response.text.strip()}")
    except Exception as e:
        print("❌ ERROR: Gemini API failed.")
        print("Details:", e)