from dotenv import load_dotenv
from anthropic import Anthropic
import anthropic

messages = []

load_dotenv()
client = Anthropic()

def cmd_help():
    print("Available commands:")
    for name, (_, description) in COMMANDS.items():
        print(f"  /{name:<6} {description}")

def cmd_clear():
    messages.clear()
    print("Chat memory cleared.")

def cmd_exit():
    print("Exiting...")
    raise SystemExit

COMMANDS = {
    "help":  (cmd_help,  "list all available commands"),
    "clear": (cmd_clear, "clear chat memory"),
    "exit":  (cmd_exit,  "exit the chatbot"),
}

def run_command(text):
    name = text[1:].strip().lower()
    if name not in COMMANDS:
        print("Command not found, try /help")
        return
    func, _ = COMMANDS[name]
    func()

def add_user_message(text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat():
    try:
        user_message = input("User: ").strip()
    except (EOFError, KeyboardInterrupt):
        cmd_exit()

    if not user_message:
        return
    if user_message.startswith("/"):
        run_command(user_message)
        return

    add_user_message(user_message)
    try:
        response = prompt()
    except anthropic.APIError as e:
        messages.pop()                 # remove the unanswered user message
        print(f"Error talking to Claude: {e}")
        return

    add_assistant_message(response)
    print("Claude: " + response)

def prompt():
    response = client.messages.create(
        model="claude-haiku-5-5",
        output_config={"effort": "low"},
        system="Respond in one sentence.",
        max_tokens=1024,
        messages=messages
    )
    # The response may start with a thinking block, so pick out the text block(s)
    text = "".join(block.text for block in response.content if block.type == "text")
    if not text:
        text = f"(no answer - stop_reason: {response.stop_reason})"
    return text

def main() :
    print("Claude: How may I help you today? (type '/help' for commands)")
    while True :
        chat()

if __name__ == '__main__' :
    main()