import uuid
import os
from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename
from app.decorators import login_required
from app.extensions import supabase

from src.pdf_utils import extract_text_from_pdf_path
from src.chunking import chunk_text
from src.vector_store import add_to_vector_db

pdf_bp = Blueprint("pdf", __name__)

@pdf_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload_pdf():
    if request.method == "POST":
        pdf_file = request.files.get("pdf")

        if not pdf_file:
            return render_template("upload.html", user=session.get("user"), error="Please upload a PDF file.")

        original_name = secure_filename(pdf_file.filename)
        if not original_name or not original_name.lower().endswith(".pdf"):
            return render_template("upload.html", user=session.get("user"), error="Only PDF files are allowed.")

        unique_name = f"{uuid.uuid4()}_{original_name}"
        user_id = session["user"]["id"]

        # ✅ Read bytes
        file_bytes = pdf_file.read()

        # ✅ Upload to Supabase Storage
        storage_path = f"{user_id}/{unique_name}"
        supabase.storage.from_("pdfs").upload(
            path=storage_path,
            file=file_bytes,
            file_options={"content-type": "application/pdf"}
        )

        # ✅ Save metadata
        pdf_row = supabase.table("pdf_files").insert({
            "user_id": user_id,
            "filename": unique_name,
            "original_filename": original_name,
            "storage_path": storage_path
        }).execute()

        if not pdf_row.data:
            return render_template("upload.html", user=session.get("user"), error="PDF saved but DB insert failed.")

        pdf_id = pdf_row.data[0]["id"]

        # ✅ temp extract for PdfReader
        os.makedirs("uploads_tmp", exist_ok=True)
        temp_path = f"uploads_tmp/{unique_name}"

        with open(temp_path, "wb") as f:
            f.write(file_bytes)

        text = extract_text_from_pdf_path(temp_path)
        chunks = chunk_text(text, chunk_size=1200, overlap=200)

        # ✅ Store chunks into pgvector
        add_to_vector_db(pdf_id, user_id, chunks)

        try:
            os.remove(temp_path)
        except:
            pass

        return redirect(url_for("chat.chat", pdf_id=pdf_id))

    return render_template("upload.html", user=session.get("user"))
