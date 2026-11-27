import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


def get_supabase_client():

    try:
        supabase_url = st.secrets["SUPABASE_URL"]
        supabase_key = st.secrets["SUPABASE_KEY"]

    except Exception:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        raise ValueError("Supabase credentials not found!")

    return create_client(supabase_url, supabase_key)


def upload_pdf(file_name, file_bytes):

    supabase = get_supabase_client()

    response = supabase.storage.from_("rag-pdfs").upload(
        path=file_name,
        file=file_bytes,
        file_options={
            "content-type": "application/pdf",
            "upsert": "true"
        }
    )

    return response


def list_pdfs():

    supabase = get_supabase_client()

    files = supabase.storage.from_("rag-pdfs").list()

    return files


def download_pdf(file_name):

    supabase = get_supabase_client()

    file_bytes = supabase.storage.from_("rag-pdfs").download(
        file_name
    )

    return file_bytes


def delete_pdf(file_name):

    supabase = get_supabase_client()

    response = supabase.storage.from_("rag-pdfs").remove(
        [file_name]
    )

    return response