"""In-page PDF viewer for static reference documents.

The viewer points its <iframe> at a real URL (Streamlit's app-static-file
server, served from app/static/ -- see .streamlit/config.toml's
`enableStaticServing`) rather than a base64 data: URI, which some
browsers/embedded previews silently navigation-block in a nested <iframe>.
reference/ stays the single committed copy of each PDF; app/static/ holds
gitignored runtime copies synced from it on page load.
"""

import shutil
from pathlib import Path

import streamlit as st

APP_STATIC_DIR = Path(__file__).resolve().parent.parent / "app" / "static"


def embed_pdf(pdf_path: Path, height: int = 900) -> None:
    """Show `pdf_path` inline. The file must exist.

    Streamlit's static handler resolves symlinks and rejects any path that
    escapes app/static/, so the file has to be a real copy there, not a
    symlink back into reference/.
    """
    static_copy = APP_STATIC_DIR / pdf_path.name
    APP_STATIC_DIR.mkdir(parents=True, exist_ok=True)
    if not static_copy.exists() or static_copy.stat().st_size != pdf_path.stat().st_size:
        shutil.copyfile(pdf_path, static_copy)

    st.markdown(
        f"""
        <iframe
            src="/app/static/{pdf_path.name}"
            width="100%"
            height="{height}"
            style="border: 1px solid #ddd; border-radius: 4px;"
            type="application/pdf">
        </iframe>
        """,
        unsafe_allow_html=True,
    )
