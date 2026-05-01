from retriever import SimpleRetriever

def main():
    retriever = SimpleRetriever()

    query = "payment issue refund"
    results = retriever.retrieve(query)

    print("\n🔎 RESULTS:\n")
    for i, r in enumerate(results, 1):
        print(f"--- Doc {i} ---")
        print(r[:200], "\n")

if __name__ == "__main__":
    main()