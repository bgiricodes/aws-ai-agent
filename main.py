from dotenv import load_dotenv
import os

load_dotenv()


def main():
    print(os.environ.get("key"))
    print("Hello from aws-ai-agent!")


if __name__ == "__main__":
    main()
