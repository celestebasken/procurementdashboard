"""Sustainable Procurement Toolkit.

Renders reference/GCLC_toolkit_2025.pdf ("Sustainable Procurement Toolkit,"
Bonnie Reiss Climate Action Fellowship 2024-2025) as an in-page interactive
PDF viewer, plus a download button. Unlike the other Reference pages, this
one isn't backed by the canonical database at all -- it's a static document
passthrough, so there's no db connection or cached query here, just the PDF
file itself.

The viewer itself lives in lib/pdf_embed.py (shared with the definition page).

Part of the unified app/Home.py multi-page shell (also still runnable
standalone via `streamlit run app/8_Sustainable_Procurement_Toolkit.py` for
local debugging).
"""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.pdf_embed import embed_pdf

# st.set_page_config() now lives in app/Home.py -- see that file's docstring.

REFERENCE_DIR = Path(__file__).resolve().parent.parent / "reference"
TOOLKIT_PDF_NAME = "GCLC_toolkit_2025.pdf"
TOOLKIT_PDF_PATH = REFERENCE_DIR / TOOLKIT_PDF_NAME


@st.cache_data(show_spinner=False)
def _load_toolkit_pdf_bytes() -> bytes | None:
    return TOOLKIT_PDF_PATH.read_bytes() if TOOLKIT_PDF_PATH.exists() else None


def main() -> None:
    st.title("Sustainable Procurement Toolkit")
    st.markdown(
        "This toolkit is designed for anyone working to make food procurement at their campus more "
        "sustainable, whether they are starting from zero or already actively involved in onboarding new "
        "sustainable products. The toolkit breaks down how to conduct sustainability reporting, investigate "
        "your institution's supply chain, and increase sustainable procurement. It's aimed at sustainability "
        "coordinators, dining managers, students, chefs, or anyone in the supply chain interested in shifting "
        "institutional levers."
    )

    pdf_bytes = _load_toolkit_pdf_bytes()
    if not pdf_bytes:
        st.caption("Toolkit PDF not found.")
        return

    st.download_button(
        "📥 Download the toolkit (PDF)",
        data=pdf_bytes,
        file_name=TOOLKIT_PDF_NAME,
        mime="application/pdf",
    )

    st.divider()

    embed_pdf(TOOLKIT_PDF_PATH)


if __name__ == "__main__":
    main()
