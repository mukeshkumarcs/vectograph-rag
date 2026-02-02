from app.retrieval.hybrid import HybridRetriever
from app.web.search import web_search
from app.agents.sufficiency import internal_sufficient
from app.agents.claude_bedrock import call_claude
from app.utils.json_guard import extract_json

import json


class OrchestratorAgent:

    def __init__(self):
        self.retriever = HybridRetriever()

    def run(self, query, doc_id=None):

        internal = self.retriever.retrieve(query, doc_id=doc_id)

        # -------------------------------------------------
        # If document is specified → NEVER web fallback
        # -------------------------------------------------

        if doc_id:

            if not internal:
                return {
                    "answer": {
                        "answer": "Not found in internal knowledge base.",
                        "citations": [],
                    },
                    "source": "internal",
                }

            result = self._synthesize_internal(query, internal)

            return {
                "answer": result,
                "source": "internal",
            }

        # -------------------------------------------------
        # Normal mode (no doc filter)
        # -------------------------------------------------

        if internal_sufficient(internal):

            result = self._synthesize_internal(query, internal)

            return {
                "answer": result,
                "source": "internal",
            }

        online = web_search(query)

        result = self._synthesize_online(query, internal, online)

        return {
            "answer": result,
            "source": "internal+online" if internal else "online",
        }

    def _synthesize_internal(self, query, chunks):

        context = "\n\n".join(
            f"[DOC={c['doc_id']} PAGE={c['page']} CHUNK={c['chunk_id']}]\n{c['text']}"
            for c in chunks[:5]
        )

        prompt = f"""
You are an AI assistant answering ONLY from the provided documents.

If the answer is not present, respond exactly:
Not found in internal knowledge base.

Return STRICT JSON:

{{
  "answer": "...",
  "citations": [
     {{"doc_id": "...", "page": 1, "chunk_id": "..."}}
  ]
}}

QUESTION:
{query}

DOCUMENTS:
{context}
"""

        out = call_claude(prompt)

        return extract_json(out)

    def _synthesize_online(self, query, internal, online):

        internal_txt = "\n".join(
            f"[DOC={c['doc_id']} PAGE={c['page']} CHUNK={c['chunk_id']}]\n{c['text']}"
            for c in internal[:3]
        )

        web_txt = "\n".join(
            f"[WEB]\n{r['title']}\n{r['content']}"
            for r in online[:3]
        )

        prompt = f"""
You are an AI assistant answering using internal documents FIRST.
Use web only if missing.

Return STRICT JSON:

{{
  "answer": "...",
  "citations": [
     {{"doc_id": "...", "page": 1, "chunk_id": "..."}},
     {{"url": "..."}}
  ]
}}

QUESTION:
{query}

INTERNAL:
{internal_txt}

WEB:
{web_txt}
"""

        out = call_claude(prompt)

        return extract_json(out)

    def close(self):
        self.retriever.close()
