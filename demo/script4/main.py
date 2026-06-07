from formatter import format_username

def print_user(username: str) -> None:
    formatted = format_username(username)
    print(f"User: {formatted}")