from project.main_agent import run_agent


def main() -> None:
    print("Running app.py demo...")
    user_input = "Hi, I am unable to log in to my account and I see an error message."
    response = run_agent(user_input)
    print("\nAI response:\n")
    print(response)


if __name__ == "__main__":
    main()
