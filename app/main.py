# app/main.py

from app.roles import ROLE_PROMPTS
from app.llm import ask_llm


def choose_role():
    """
    Show roles and let user select one
    """
    print("\n Available roles:")
    for r in ROLE_PROMPTS:
        print(f" - {r}")

    role = input("\nChoose role: ").strip().lower()

    if role not in ROLE_PROMPTS:
        print("Invalid role selected.")
        return None

    return role


def main():
    print("=" * 50)
    print("MINI GPT (Gemini Powered Role Chatbot)")
    print("=" * 50)

    role = choose_role()
    if not role:
        return

    role_prompt = ROLE_PROMPTS[role]

    print(f"\n Role selected: {role}")
    print("Type 'exit' to quit\n")

    # chat memory
    chat_history = []

    while True:
        query = input(f"[{role}] You: ").strip()

        if not query:
            continue

        if query.lower() in ["exit", "quit", "bye"]:
            print("\n Goodbye!")
            break

        # add history
        chat_history.append(f"User: {query}")

        # combine history (last 6 msgs only to save tokens)
        history_text = "\n".join(chat_history[-6:])

        # ask gemini
        answer = ask_llm(role_prompt, history_text)

        print("\n AI:")
        print(answer)
        print("-" * 50)

        chat_history.append(f"AI: {answer}")


if __name__ == "__main__":
    main()
