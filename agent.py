import os
from datetime import datetime

from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

NOTES_FILE = "notes.txt"

model = OllamaModel (
    "qwen3.5:2b",
    provider=OllamaProvider(base_url="http://localhost:11434/v1")
)




def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().strftime("%A, %B %d, %Y at %I: %M %p") ##Date and time







def calculate(expression: str) -> str:
    """Evaluate a math expression, e.g. '21 * 3 +1 '."""
    print(f"[TOOL CALLED] calculate({expression!r})")
    if not set(expression) <= set("0123456789+-*/(). "):
        return "Error: only numbers and  + - * / ( ) are allowed "
    try:
        return str(eval(expression))
    except Exception as error:
        return f"Error : {error}"








def save_note(note: str) -> str:
    """save a short note so I can recall it later"""
    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(f"- {note}\n")
    return "Note saved."

def read_note() -> str:
    """read back all the perviously saved notes."""
    if not os.path.exists(NOTES_FILE):
        return "No notes saved yet."
    with open (NOTES_FILE, encoding="utf-8") as file:
        return file.read()

agent = Agent(
    model, 
    tools=[get_current_time,calculate,save_note,read_note ],
    instructions=(
        "You are a helpful assistant running 100% locally."
        "Use your tool whenever they can to help answer the question"
        "Keep your answers short and freidnly"
    ),
)



def main():
    print("local agent ready! type 'quit' to exit. \n")
    history = []
    while True:
        user_input = input ("You: ")
        if user_input.strip().lower() in ("quit", "exit"):
            break
        result = agent.run_sync(user_input, message_history=history)
        history = result.all_messages()
        print(f"\nAgent : {result.output}\n ")

if __name__ == "__main__":
    main()
     