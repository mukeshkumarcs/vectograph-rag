from app.agents.orchestrator import OrchestratorAgent

agent = OrchestratorAgent()

tests = [
    {
        "pdf": "pdf_a",
        "question": "Explain how muscle spindles work."
    },
    {
        "pdf": "pdf_b",
        "question": "Summarize the main topic discussed in this document."
    },
    {
        "pdf": "pdf_handwritten",
        "question": "What key points are mentioned in the handwritten notes?"
    },
    {
        "pdf": "pdf_long_arabic",
        "question": "لخص الموضوع الرئيسي في هذا المستند."
    }
]

for t in tests:

    print("\n" + "=" * 80)
    print(f"PDF TEST → {t['pdf']}")
    print("QUESTION:", t["question"])

    result = agent.run(
    t["question"],
    doc_id=t["pdf"]
    )

    print("\nANSWER:\n", result["answer"]["answer"])
    print("\nSOURCE:", result["source"])

    print("\nCITATIONS:")
    for c in result["answer"]["citations"]:
        print(c)

agent.close()
