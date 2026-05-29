import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)

class GeminiChatbot:

    def __init__(self):

        self.model = genai.GenerativeModel(
            model_name="gemini-2.0-flash"
        )

        self.chat = self.model.start_chat(history=[])

    def ask(self, message):

        try:
            response = self.chat.send_message(message)
            return response.text

        except Exception as e:
            return "⚠️ Your daily Gemini API key limit is over. Please try again later or use a new API key."