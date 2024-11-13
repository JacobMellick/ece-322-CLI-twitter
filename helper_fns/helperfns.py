def get_menu_choice(prompt, choices):
    """
    Display the prompt and return the user's validated choice.

    Parameters:
    - prompt: A string prompt to display to the user.
    - choices: A dictionary mapping choice keys to their descriptions.

    Returns:
    - The key corresponding to the user's choice.
    """
    while True:
        if prompt:
            print(prompt)
        for key, desc in choices.items():
            print(f"Enter {key} to {desc}")
        response = input("Your choice: ").strip()
        if response in choices:
            return response
        else:
            print("Invalid Response. Try again.\n")
