from app.rag.pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline()

    question = "What is the minimum balance required for a savings account?"

    print("\nCUSTOMER QUESTION")
    print("=" * 60)
    print(question)

    result = pipeline.generate_answer(question)

    print("\nGENERATED ANSWER")
    print("=" * 60)
    print(result["answer"])

    print("\nRETRIEVED SOURCES")
    print("=" * 60)

    for source in result["sources"]:

        print("\nDocument:", source["document"])
        print("Section:", source["section"])
        print("Page:", source["page"])
        print("Relevance:", round(source["relevance_score"], 4))


if __name__ == "__main__":
    main()