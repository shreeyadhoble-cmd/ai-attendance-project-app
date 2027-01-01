import os
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError
from supabase import create_client, Client


def _get_config(name: str) -> str | None:
    try:
        value = st.secrets.get(name)
        if value is not None and str(value).strip():
            return str(value).strip()
    except StreamlitSecretNotFoundError:
        pass

    value = os.environ.get(name)
    if value is not None and value.strip():
        return value.strip()
    return None


SUPABASE_URL = _get_config("SUPABASE_URL")
SUPABASE_KEY = _get_config("SUPABASE_KEY")

missing = [
    name for name, val in [("SUPABASE_URL", SUPABASE_URL), ("SUPABASE_KEY", SUPABASE_KEY)] if not val
]
if missing:
    msg = (
        f"Missing Supabase configuration: {', '.join(missing)}. "
        "Set them in .streamlit/secrets.toml or as environment variables."
    )
    st.error(msg)
    raise RuntimeError(msg)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)