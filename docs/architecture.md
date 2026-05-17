 1. Overview        →Naye developers ko codebase samajhne mein 2-3 hafte lagte hain.
                     Docs incomplete hain, code review mein context missing hota hai.

                     Hum ek AI assistant bana rahe hain jo codebase index kare
                     aur natural language questions ka jawab de — code se, docs se nahi.

                     V1 scope: Local repo indexing, REST API, single user.
                     V1 out of scope: Real-time sync, UI, multi-user auth.




 2. Problem         → Pain: Naye developer ko productive hone mein 2-3 hafte lagte hain.
                        Senior developers ka 30% time onboarding questions mein jaata hai.

                  Existing solutions fail kyun:
                  - IDE agents: sirf ek user, setup chahiye, code review mein kaam nahi aata
                  - Static docs: outdated rehti hain, code se sync nahi hoti

                  Specific gaps:
                  - "Yeh function aur kahan call hota hai?" — dhundhna padta hai manually
                  - "Authentication kahan handle hoti hai?" — 10 files kholni padti hain
                  - "Payment flow kaisa kaam karta hai?" — senior se poochho ya guess karo






 3. Architecture    →  "Har step pe data kaisa dikhta hai?"

                        Git repo        → raw .py, .js, .md files
                            ↓
                        File loader     → {path: "auth.py", content: "def login()..."}
                            ↓
                        Chunker         → {path: "auth.py", chunk: "def login()...", index: 0}
                            ↓
                        Embedder        → {chunk: "...", vector: [0.1, 0.2, ...], model: "BAAI"}
                            ↓
                        ChromaDB        → stored with metadata
                            ↓
                        User query      → "authentication kahan hai?"
                            ↓
                        Query embed     → [0.3, 0.1, ...] — same model se
                            ↓
                        Retriever       → top 3 similar chunks
                            ↓
                        LLM (Groq)      → context + query → answer




 4. Components      →     Component 1: File Loader
                            Kaam: GitHub repo ya local folder se files padhna
                            Tech: GitPython + Python pathlib
                            Kyun: Simple, free, local kaam karta hai

                          Component 2: Chunker
                            Kaam: Large files ko manageable pieces mein todna
                            Tech: LangChain RecursiveCharacterTextSplitter
                            Kyun: Code ke structure ko samajhta hai — function boundaries pe todhta hai

                          Component 3: Embedding Model
                            Kaam: Text ko vectors mein convert karna
                            Tech: BAAI/bge-small-en-v1.5 (HuggingFace)
                            Kyun: Free, local, good quality

                          Component 4: Vector Database
                            Kaam: Vectors store aur search karna
                            Tech: ChromaDB
                            Kyun: Local, free, setup easy

                          Component 5: LLM
                            Kaam: User question ka answer banana
                            Tech: Groq (llama3-8b)
                            Kyun: Free tier hai, fast hai

                          Component 6: API Layer
                            Kaam: Frontend/Slack ko interface dena
                            Tech: FastAPI
                            Kyun: Fast, async, auto docs





5. Data Flow       → "Do flows hain — ingestion aur query — dono likhne chahiye"

                    FLOW 1 — Ingestion (ek baar hota hai):
                    User repo path deta hai
                        → loader saari files padhta hai
                        → chunker chunks banata hai
                        → embedder vectors banata hai
                        → ChromaDB mein store hota hai
                        → "Indexing complete" message

                    FLOW 2 — Query (har baar hota hai):
                    User question poochhhta hai
                        → same embedding model se question embed hota hai
                        → ChromaDB mein top 3 similar chunks dhundhe jaate hain
                        → chunks + question Groq ko jaata hai
                        → Groq answer deta hai
                        → user ko answer milta hai            


6. Failure Handling → Problem 1: 5000+ line files
                        Kya hoga:  Memory overflow, slow processing
                        Solution:  File size check karo — 500KB se badi file skip karo
                                Log mein likho "skipped: auth.py (too large)"

                        Problem 2: Multi-hop questions
                        Kya hoga:  "Yeh function call karne wala function kahan hai?"
                                — single retrieval miss karega
                        Solution:  V1 mein acknowledge karo limitation
                                V2 mein graph-based retrieval use karenge

                        Problem 3: LLM timeout
                        Kya hoga:  Groq slow ho toh user wait karega
                        Solution:  30 second timeout set karo
                                Error message: "Try again in a moment"

                        Problem 4: Empty codebase / wrong path
                        Kya hoga:  Koi files nahi milegi — crash
                        Solution:  Path validate karo before indexing



7. Future Scope    → V2 (next quarter):
                    - Multi-hop retrieval — "yeh function call karne wala kahan hai?"
                    - Fresher mode — simplified explanations with diagrams
                    - Re-indexing — repo update pe automatic re-index

                    V3 (future):
                    - Slack integration — PR review mein directly poochho
                    - Multi-repo — ek saath multiple repos index karo
                    - Private deployment — company ke server pe