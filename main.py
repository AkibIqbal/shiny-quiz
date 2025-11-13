from shiny import App, ui, render, reactive
import os
from dotenv import load_dotenv
from chatlas import ChatOpenAI, ChatGoogle
load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")


app_ui = ui.page_fluid(
    ui.h1("Chatbot Test App", style="text-align:center;"),
    ui.chat_ui("chat")
)

def server(input, output, session):
  DEFAULT_CHAT_MESSAGE = "Are you ready to start the statistics quiz? Please choose a difficulty level: easy, medium, or hard. Feel free to ask for help at any time if you need assistance."
  chat = ui.Chat("chat", messages=[DEFAULT_CHAT_MESSAGE])

  chat_client = ChatGoogle(
    api_key=api_key,
    system_prompt="You are an helpful assistant that take quiz about statistics. Firstly, ask the user to choose a difficulty level: easy, medium, or hard. Based on the chosen level, generate a 5 multiple-choice questions one by one related to statistics. After the user answers each question, don't provide immediate feedback on whether their answer was correct or incorrect and ask another question. If user need hint, you can provide. But don't give them the answer or example. At the end of the quiz, give the user a summary of their performance, including the number of correct answers and their overall score. Then provide the feedback. Encourage the user to try again or explore more topics in statistics.",
    # model="gpt-4o-mini"
    model="gemini-2.0-flash"
  )

  @chat.on_user_submit
  async def perform_chat(user_input: str):
    response = await chat_client.stream_async(user_input)
    await chat.append_message_stream(response)

app = App(app_ui, server)
