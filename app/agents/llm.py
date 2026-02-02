from app.retrieval.hybrid import HybridRetriever
from app.web.search import web_search
from app.agents.sufficiency import internal_sufficient
from app.agents.local_llm import local_answer  # new
import json

class OrchestratorAgent:

    def __init__(self):
        self.retriever = HybridRetriever()

    def run(self, query):

        internal = self.retriever.retrieve(query)

        if internal_sufficient(internal):
            return {
                "answer": self._synthesize_internal(query, internal),
                "source": "internal"
            }

        online = web_search(query)

        return {
            "answer": self._synthesize_online(query, internal, online),
            "source": "internal+online" if internal else "online"
        }

    def _synthesize_internal(self, query, chunks):

        context = "\n\n".join(c["text"] for c in chunks[:3])

        prompt = f"""
Use ONLY the text below to answer the question:

{context}

Question:
{query}
"""

        answer = local_answer(prompt)

        return {
            "answer": answer,
            "citations": [
                {"doc_id": c["doc_id"], "page": c["page"], "chunk_id": c["chunk_id"]}
                for c in chunks[:3]
            ]
        }

    def _synthesize_online(self, query, internal, online):

        internal_txt = "\n".join(c["text"] for c in internal[:2])
        web_txt = "\n".join(f"{r['title']}: {r['content']}" for r in online[:2])

        prompt = f"""
Use the following internal knowledge and web text to answer:

Internal:
{internal_txt}

Web:
{web_txt}

Question:
{query}
"""

        answer = local_answer(prompt)

        return {
            "answer": answer,
            "citations": [
                *[
                    {"doc_id": c["doc_id"], "page": c["page"], "chunk_id": c["chunk_id"]}
                    for c in internal[:2]
                ],
                *[
                    {"url": r["url"]}
                    for r in online[:2]
                ]
            ]
        }

    def close(self):
        self.retriever.close()
