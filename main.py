import requests

def hello_world():
    """Simple hello world function"""
    return "Hello, World!"

def get_cat_fact():
    """Get a random cat fact from the internet"""
    try:
        response = requests.get("https://catfact.ninja/fact")
        response.raise_for_status()  # Check if request was successful
        data = response.json()
        return data["fact"]
    except requests.RequestException as e:
        return f"Sorry, couldn't get a cat fact: {e}"

def main():
    print("🐱 Here's a random cat fact for you:")
    cat_fact = get_cat_fact()
    print(f"   {cat_fact}")

if __name__ == "__main__":
    main()