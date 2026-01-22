# PDF.AI — Chat With Your PDFs (Flask + Supabase + Gemini + pgvector)

PDF.AI is a full-stack AI-powered web application that lets users upload PDFs and chat with them using natural language.  
The assistant answers **strictly based on the uploaded PDF content** and rejects questions that are outside the document context.

This project is built using **Flask + Tailwind CSS UI**, **Supabase Auth (Email + Google)**, **Supabase Storage** for PDF uploads, **Supabase pgvector** for semantic search, and **Google Gemini** for embeddings + answer generation.

---

## 🚀 Features

✅ **Upload PDF & Start Chat**  
Upload any PDF and instantly begin asking questions.

✅ **PDF-Only Answers (No Hallucinations)**  
If the answer is not present inside the PDF context, the assistant replies:  
`Is PDF me iska answer available nahi hai.`

✅ **Semantic Search (pgvector)**  
PDF content is chunked, embedded using Gemini embeddings, and stored in Supabase using pgvector for fast similarity search.

✅ **Chat History Stored**  
Each chat message is stored in Supabase so users can continue conversations later.

✅ **Authentication**
- Email + Password Login
- Google OAuth Login
- Profile completion flow if user info is missing

✅ **Premium Dark Glass UI**
Modern futuristic UI using Tailwind CSS (dark glass theme, sidebar history, smooth UX).

✅ **Smart Summary Command**
Type `summary` or `summarize` to generate a structured summary of the PDF.

---

## 🧠 Tech Stack

**Backend**
- Flask (Python)
- Google Gemini API (LLM + Embeddings)

**Database / Auth / Storage**
- Supabase Auth (Email + Google)
- Supabase PostgreSQL
- Supabase Storage (PDF file uploads)
- Supabase pgvector (vector similarity search)

**Frontend**
- HTML + Jinja Templates
- Tailwind CSS (Premium dark glass UI)

---

## 📂 Project Flow (How it Works)

1. User logs in (Email/Password or Google).
2. User uploads a PDF.
3. PDF is saved in **Supabase Storage**.
4. Text is extracted and divided into chunks.
5. Each chunk is embedded using Gemini Embeddings.
6. Embeddings are stored in **Supabase pgvector**.
7. User chats with the PDF:
   - Query → embedding → pgvector similarity search → best chunks
   - Gemini generates answer only from retrieved context

---

## ⚙️ Setup (Local)

### 1) Install dependencies
```bash
pip install -r requirements.txt
