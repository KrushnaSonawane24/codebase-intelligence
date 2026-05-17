project-name/
│
├── backend/
│   ├── src/
│   │   ├── ingestion/
│   │   │   ├── __init__.py
│   │   │   ├── loader.py        → DATA IN
│   │   │   ├── chunker.py       → PROCESS
│   │   │   └── embedder.py      → PROCESS
│   │   │
│   │   ├── retrieval/
│   │   │   ├── __init__.py
│   │   │   ├── vector_store.py  → STORE
│   │   │   └── retriever.py     → THINK
│   │   │
│   │   ├── agent/
│   │   │   ├── __init__.py
│   │   │   ├── chain.py         → THINK (sab connect karta hai)
│   │   │   └── prompts.py       → THINK (LLM instructions)
│   │   │
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── main.py          → EXPOSE (app start)
│   │   │   ├── routes.py        → EXPOSE (endpoints)
│   │   │   └── schemas.py       → EXPOSE (request/response format)
│   │   │
│   │   └── core/
│   │       ├── __init__.py
│   │       ├── config.py        → .env padhna, settings
│   │       └── logger.py        → logging setup
│   │
│   ├── tests/
│   │   ├── test_loader.py
│   │   ├── test_chunker.py
│   │   └── test_retriever.py
│   │
│   ├── .env.example
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/          → reusable UI pieces
│   │   │   ├── ChatBox.jsx
│   │   │   └── FileUpload.jsx
│   │   │
│   │   ├── pages/               → full pages
│   │   │   ├── Home.jsx
│   │   │   └── Dashboard.jsx
│   │   │
│   │   ├── services/            → backend se baat karna
│   │   │   └── api.js           → fetch/axios calls yahan
│   │   │
│   │   ├── hooks/               → reusable logic
│   │   │   └── useChat.js
│   │   │
│   │   └── App.jsx
│   │
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── docs/
│   ├── architecture.md
│   └── api.md
│
├── docker-compose.yml           → ek command mein sab run
└── README.md






1. PROBLEM    → Kya dard hai? Kisko hai? Numbers mein?
2. SOLUTION   → Ek line mein — kya banana hai?
3. FLOW       → Data kahan se aayega, kahan jaayega?
4. RISKS      → Kya toot sakta hai?

Tera project ke liye abhi:Example: Codebase Intelligence Tool
1. PROBLEM  → Naye developers ko codebase samajhne mein weeks lagte hain.
              Docs incomplete hain. Code review mein context missing hota hai.

2. SOLUTION → Ek AI assistant jo codebase ko index kare aur
              natural language questions ka jawab de.

3. FLOW     → GitHub repo → files read → chunks → embeddings →
              ChromaDB → user query → retrieve → LLM → answer

4. RISKS    → Large files parse nahi honge. LLM timeout. 
              Embeddings outdated ho jayenge repo update pe.






Naye project milne pe kaise sochein — process
Jab koi bhi project assign ho — code mat kholo pehle. Yeh karo:
Step 1 — Problem ek line mein likho
          "User kya karna chahta hai?"

Step 2 — Actors list karo
          "Kaun kaun involved hai?"
          User, Database, External API, LLM — sab naam do

Step 3 — Flow draw karo (kagaz pe bhi chalega)
          Data kahan se aata hai → kahan jaata hai

Step 4 — Flow ke har step ke liye ek file
          Har step = DATA IN / PROCESS / STORE / THINK / EXPOSE

Step 5 — Ab folder banao, files banao, tab code likho



Architecture.md ====================================

## 1. Overview        → 3 lines — kya banaya, kyu
## 2. Problem         → Pain + numbers + scope in/out
## 3. Architecture    → Diagram — har component, arrows
## 4. Components      → Kya karta hai + kyu yeh technology
## 5. Data Flow       → Step by step — input se output tak
## 6. Failure Handling → Kya tootega, kya karenge tab
## 7. Future Scope    → V2 mein kya aayega




========================================================
Build karne ka order — yahi galti hoti hai sabse zyada
❌ Galat order:
Docker → Full agent → Full RAG → API → Sab toot gaya

✅ Sahi order:
1. Ek file index ho       → test karo
2. Ek query ka jawab aaye → test karo
3. 10 files index ho      → test karo
4. API se same kaam ho    → test karo
5. Agent add karo         → test karo
6. Docker + deploy        → done



Confusion isliye hoti hai kyunki tu file ka naam dekh ke sochta hai kya likhu. Ulta soch — pehle kaam decide karo, phir file ka naam automatic aayega.
5 kaam yaad rakh — DATA IN, PROCESS, STORE, THINK, EXPOSE. Koi bhi project, koi bhi technology — yahi rahega.

Code likhne ka order — hamesha yahi
Bottom-up. Hamesha.
1. Models       → DB tables — data kaisa dikhega?
2. Repository   → DB queries — data kaise aayega/jayega?
3. Service      → Logic — kya hoga data ke saath?
4. Routes       → API — bahar kaise milega?
5. Tests        → Sahi kaam kar raha hai?
Kyun bottom-up?
Route likhne se pehle service exist karni chahiye.
Service likhne se pehle repository exist karni chahiye.
Repository likhne se pehle model exist karna chahiye.
Ulta likha toh har file mein placeholder likhega — pass, TODO, return None — aur confuse hoga.





Projects ke types — alag alag hote hain but sochna same

TYPE 1 — CRUD App (Salon, E-commerce, Todo)
─────────────────────────────────────────
Sochna:  User kya karega? → DB mein kya save hoga?
Flow:    User → API → Service → DB → wapas
Files:   models → repository → service → routes
Example: Salon app, Blog, Inventory system

TYPE 2 — AI/RAG App (Codebase tool, Chatbot)
─────────────────────────────────────────────
Sochna:  Data kahan se aayega? → LLM ko kya dena hai?
Flow:    Data → chunks → embeddings → DB →
         query → retrieve → LLM → answer
Files:   loader → chunker → embedder →
         vector_store → chain → routes
Example: Tera codebase intelligence tool

TYPE 3 — Integration App (Webhook, Automation)
───────────────────────────────────────────────
Sochna:  Bahar se kya aayega? → Kya karna hai uske saath?
Flow:    External event → validate → process → store/notify
Files:   webhook handler → processor → service → routes
Example: Payment gateway, Notification system

TYPE 4 — Data Pipeline (Analytics, ETL)
────────────────────────────────────────
Sochna:  Data kahan se? → Transform kya? → Kahan jaayega?
Flow:    Source → extract → transform → load → destination
Files:   extractor → transformer → loader → scheduler
Example: Sales dashboard, Log processor 





Build karne se pehle — yeh ek page likho (hamesha)
PROJECT NAME: _______________

TYPE: CRUD / AI / Integration / Pipeline

USER: kaun use karega?
______________________________

FEATURES (sirf 3-5 — v1 mein):
1. ___________________________
2. ___________________________
3. ___________________________

EK FEATURE KA FLOW (sabse important feature):
User → ___ → ___ → ___ → DB → wapas

DATA (main entities):
Entity 1: ___ (fields: ___, ___, ___)
Entity 2: ___ (fields: ___, ___, ___)

RISKS:
1. ___________________________
2. ___________________________
Yeh page fill hua → tab IDE kholo.

|
|
|
examples you really need to check 
|
|
|


Bhai, teen alag types ke real examples deta hun — tera codebase tool, salon app, aur ek aur. Dekh kaise fill hota hai.

Example 1 — Tera Project (AI Type)
PROJECT NAME: Codebase Intelligence Tool

TYPE: AI

USER: Naye developers jo kisi unfamiliar codebase mein
      join hue hain

FEATURES (v1):
1. GitHub repo ya local folder index karo
2. Natural language question poochho codebase ke baare mein
3. Relevant files aur functions ka jawab mile

EK FEATURE KA FLOW (question poochna):
User → POST /query → chain.py → retriever →
ChromaDB → relevant chunks → LLM → answer → wapas

DATA:
Entity 1: Document
          (fields: file_path, content, chunk_index, embedding)

Entity 2: Query Log
          (fields: id, question, answer, timestamp, repo_name)

RISKS:
1. Large files (10k+ lines) — memory issue hoga
2. LLM timeout — 30 second se zyada laga toh user wait karega






Example 2 — Salon App (CRUD Type)
PROJECT NAME: Salon Booking App

TYPE: CRUD

USER: Customer (appointment book kare)
      Barber (apni schedule dekhe)
      Owner (sab manage kare)

FEATURES (v1):
1. Customer appointment book kare
2. Barber apni appointments dekhe
3. Owner barbers add/remove kare

EK FEATURE KA FLOW (appointment book karna):
Customer → POST /appointments → validate →
check availability → DB save → confirmation wapas

DATA:
Entity 1: Appointment
          (fields: id, customer_name, barber_id,
                   service, datetime, status)

Entity 2: Barber
          (fields: id, name, phone, working_hours, is_active)

RISKS:
1. Double booking — ek barber ko ek time pe
   do appointments na ho jaayein
2. Barber delete ho toh uski appointments ka kya hoga




Example 3 — Payment Webhook (Integration Type)
PROJECT NAME: Payment Notification System

TYPE: Integration

USER: Backend system (Razorpay se events receive kare)
      Admin (payment status dashboard dekhe)

FEATURES (v1):
1. Razorpay webhook receive karo
2. Payment success/fail DB mein update karo
3. Customer ko email bhejo

EK FEATURE KA FLOW (payment success):
Razorpay → POST /webhook → validate signature →
order status update → email service → done

DATA:
Entity 1: Order
          (fields: id, user_id, amount,
                   status, razorpay_order_id)

Entity 2: Payment Event
          (fields: id, order_id, event_type,
                   payload, received_at)

RISKS:
1. Same webhook do baar aaye — duplicate processing na ho
2. Email service down ho toh payment update toh ho
   but email fail — kaise handle karein
