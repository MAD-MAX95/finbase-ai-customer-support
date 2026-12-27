from app.rag.llm import GeminiLLM


def main():

    llm = GeminiLLM()

    prompt = """
    You are a FinTech customer support assistant.

    Answer this question in simple language:

    What is a savings account?
    """

    print("\nTesting Gemini connection...\n")

    answer = llm.generate_response(prompt)

    print("GEMINI RESPONSE")
    print("=" * 50)
    print(answer)
    print("=" * 50)


if __name__ == "__main__":
    main()