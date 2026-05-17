# chain.py
# Purpose: Connect Retriever + LLM
# System Design: Orchestration Layer

import sys
from pathlib import Path
from groq import Groq

sys.path.append(str(Path(__file__).parent.parent / "retrieval"))
sys.path.append(str(Path(__file__).parent.parent / "ingestion"))
from retriever import Retriever

SYSTEM_PROMPT = """You are an expert codebase assistant.

Your job:
- Answer the user's question using the provided code chunks
- Only answer from the code — not from your own knowledge
- If the answer is not in the code → "This was not found in the codebase"
- Mention file names where relevant code exists
- Keep answers short and clear

Important: Never hallucinate."""


class CodebaseChain:

    def __init__(self, groq_api_key: str):
        self.retriever = Retriever()
        self.llm = Groq(api_key=groq_api_key)
        self.model = "llama-3.1-8b-instant"
        print("CodebaseChain ready!")

    def _build_prompt(self, question: str, chunks: list[dict]) -> str:
        context = ""
        for i, chunk in enumerate(chunks):
            context += f"\n--- File {i+1}: {chunk['path']} ---\n"
            context += chunk['chunk']
            context += "\n"

        return f"""These are the relevant sections from the codebase:

{context}

User's question: {question}

Answer:"""

    def answer(self, question: str) -> dict:
        # Step 1 — find relevant chunks
        chunks = self.retriever.retrieve(question)

        if not chunks:
            return {
                "answer": "No relevant code found in this codebase.",
                "sources": []
            }

        # Step 2 — build the prompt
        prompt = self._build_prompt(question, chunks)

        # Step 3 — get answer from LLM
        response = self.llm.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=1000
        )

        answer_text = response.choices[0].message.content
        sources = list(set([c["path"] for c in chunks]))

        return {
            "answer": answer_text,
            "sources": sources,
            "chunks_used": len(chunks)
        }


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("GROQ_API_KEY not found — add it to .env")
        exit(1)

    chain = CodebaseChain(groq_api_key=api_key)

    questions = [
        "where is anthropic's  called?",
        
    ]

    for q in questions:
        print(f"\nQuestion: {q}")
        print("-" * 50)
        result = chain.answer(q)
        print(f"Answer: {result['answer']}")
        print(f"Sources: {result['sources']}")