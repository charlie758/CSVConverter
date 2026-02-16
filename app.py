import streamlit as st
from shared import inject_css, render_header, render_footer

st.set_page_config(
    page_title="CSV Converter Suite | Highline Commerce",
    page_icon="📦",
    layout="centered",
)

inject_css()

render_header(
    "Highline Commerce CSV Converters",
    "Select a converter below or use the sidebar to navigate",
)

# ── Converter Directory ──
st.subheader("Available Converters")

st.markdown(
    """
<a href="/Shopify_to_Packiyo_PO" target="_self" style="text-decoration:none;">
<div class="converter-card">
    <h3>Shopify → Packiyo PO</h3>
    <p>Convert a Shopify inventory export into a Packiyo Purchase Order CSV.
       Upload your inventory file, fill in PO details, and download the formatted CSV
       ready to import into Packiyo.</p>
</div>
</a>
""",
    unsafe_allow_html=True,
)

# ── Placeholder for future converters ──
st.markdown(
    """
<div class="converter-card" style="opacity:0.5;">
    <h3>More converters coming soon</h3>
    <p>Additional CSV converters will appear here as they are added.</p>
</div>
""",
    unsafe_allow_html=True,
)

render_footer()
