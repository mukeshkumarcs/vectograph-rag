from app.agents.orchestrator import OrchestratorAgent

agent = OrchestratorAgent()

query = "اشرح كيف تعمل المغازل العضلية"

result = agent.run(query)

print("\nANSWER:\n", result["answer"]["answer"])
print("\nSOURCE:", result["source"])

print("\nCITATIONS:")
for c in result["answer"]["citations"]:
    print(c)

agent.close()
