"""
Shared styling, helpers, and components for all HLC converters.
Import this module in every page to get consistent branding.
"""
import streamlit as st
import base64
import streamlit.components.v1 as components


# ──────────────────────────────────────────────
#  Brand CSS  (call once per page)
# ──────────────────────────────────────────────
def inject_css():
    """Inject the full Highline Commerce CSS into the current page."""
    st.markdown(
        """
<style>
  /* ── Global ── */
  .stApp { background-color: #F8FAFC; }

  /* ── Header Banner ── */
  .hlc-header {
    background: linear-gradient(135deg, #1B2A4A 0%, #2D4A7A 100%);
    padding: 2.2rem 1.5rem 1.8rem;
    border-radius: 14px;
    margin-bottom: 1.6rem;
    text-align: center;
  }
  .hlc-header h1 {
    color: #FFFFFF; font-size: 1.75rem; font-weight: 700; margin: 0;
  }
  .hlc-header p {
    color: #CBD5E1; font-size: 0.92rem; margin-top: 0.4rem;
  }

  /* ── Step Badges ── */
  .step-badge {
    background-color: #1B2A4A; color: #fff;
    padding: 4px 14px; border-radius: 20px;
    font-size: 0.78rem; font-weight: 600;
    display: inline-block; margin-bottom: 0.3rem;
  }

  /* ── Buttons ── */
  .stDownloadButton > button,
  .stFormSubmitButton > button,
  .stApp .stFormSubmitButton > button,
  .stApp [data-testid="stForm"] .stFormSubmitButton > button,
  .stApp [data-testid="stFormSubmitButton"] > button {
    background-color: #1B2A4A !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    width: 100% !important;
    min-height: 3.2rem !important;
    padding: 0.75rem 2.5rem !important;
    text-align: center !important;
    line-height: 1.4 !important;
    white-space: nowrap !important;
    box-sizing: border-box !important;
  }
  /* Inner elements: white text, centered */
  .stFormSubmitButton > button *,
  .stApp .stFormSubmitButton > button *,
  .stApp [data-testid="stForm"] .stFormSubmitButton > button * {
    color: #FFFFFF !important;
    margin: 0 !important;
    padding: 0 !important;
  }
  .stDownloadButton > button *,
  .stApp .stDownloadButton > button * {
    color: #FFFFFF !important;
  }
  .stDownloadButton > button:hover,
  .stFormSubmitButton > button:hover {
    background-color: #2D4A7A !important;
  }
  /* Force submit button container full width */
  .stFormSubmitButton,
  .stApp .stFormSubmitButton,
  .stApp [data-testid="stFormSubmitButton"] {
    width: 100% !important;
    clear: both !important;
  }

  /* ── Info / Summary Box ── */
  .info-box {
    background-color: #EFF6FF;
    border-left: 4px solid #3B82F6;
    padding: 0.9rem 1rem;
    border-radius: 0 8px 8px 0;
    margin: 0.8rem 0 1.2rem;
    font-size: 0.92rem;
  }

  /* ── Force light color-scheme globally ── */
  .stApp { color-scheme: light !important; }

  /* ── Dark text for Streamlit form/content areas only ── */
  .stApp [data-testid="stFormSubmitButton"] label,
  .stApp [data-testid="stForm"] label,
  .stApp [data-testid="stForm"] p,
  .stApp [data-testid="stForm"] span,
  .stApp .stTextInput label,
  .stApp .stSelectbox label,
  .stApp .stMultiSelect label,
  .stApp .stDateInput label,
  .stApp [data-testid="stWidgetLabel"] {
    color: #1E293B !important;
  }
  /* Subheadings */
  .stApp [data-testid="stSubheader"],
  .stApp h2, .stApp h3 {
    color: #1E293B !important;
  }
  /* Help-text / descriptions under form fields */
  .stApp [data-testid="stTooltipContent"],
  .stApp [data-testid="InputInstructions"],
  .stApp [data-testid="stWidgetLabel"] small,
  .stApp [data-testid="stWidgetLabel"] .caption {
    color: #64748B !important;
  }
  /* Field label + description pairs */
  .field-label {
    color: #1E293B !important;
    font-weight: 600;
    font-size: 0.9rem;
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
    line-height: 1.2;
  }
  .field-desc, .stApp .field-desc, .stApp p.field-desc,
  .stApp [data-testid="stForm"] .field-desc,
  .stApp [data-testid="stMarkdownContainer"] .field-desc {
    color: #64748B !important;
    font-size: 0.78rem !important;
    margin: 0.15rem 0 0.15rem 0 !important;
    padding: 0 !important;
    line-height: 1.2 !important;
    text-align: left !important;
  }
  /* Remove extra spacing Streamlit adds between markdown blocks */
  .stApp [data-testid="stForm"] [data-testid="stMarkdownContainer"] {
    margin-bottom: -0.7rem;
  }
  /* Placeholder text */
  .stApp input::placeholder, .stApp textarea::placeholder {
    color: #94A3B8 !important;
  }
  /* Input fields */
  .stApp input, .stApp select, .stApp textarea,
  .stApp [data-baseweb="input"] input,
  .stApp [data-baseweb="select"] div {
    color: #1E293B !important;
    background-color: #FFFFFF !important;
    caret-color: #1E293B !important;
  }
  /* File uploader – only the label + file-name text, NOT the drop zone */
  .stApp [data-testid="stFileUploader"] label,
  .stApp [data-testid="stFileUploader"] [data-testid="stMarkdownContainer"],
  .stApp [data-testid="stFileUploaderFileName"] {
    color: #1E293B !important;
  }
  /* File uploader drop zone – keep light text on dark bg */
  .stApp [data-testid="stFileUploaderDropzone"],
  .stApp [data-testid="stFileUploaderDropzone"] span,
  .stApp [data-testid="stFileUploaderDropzone"] small,
  .stApp [data-testid="stFileUploaderDropzone"] button {
    color: #FFFFFF !important;
  }
  /* Success / error alert text */
  .stApp [data-testid="stAlert"] p,
  .stApp [data-testid="stAlert"] span {
    color: #1E293B !important;
  }
  /* Info box text */
  .info-box, .info-box * { color: #1E293B !important; }

  /* ── Preserve white text on dark-background custom elements ── */
  .hlc-header, .hlc-header * { color: inherit; }
  .hlc-header h1 { color: #FFFFFF !important; }
  .hlc-header p  { color: #CBD5E1 !important; }
  .step-badge    { color: #FFFFFF !important; }

  /* ── Download link styled as button (works in Notion iframes) ── */
  .dl-link {
    display: inline-block;
    width: 100%;
    text-align: center;
    background-color: #1B2A4A;
    color: #FFFFFF !important;
    padding: 0.65rem 2rem;
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.95rem;
    text-decoration: none !important;
    margin-top: 0.5rem;
    transition: background-color 0.2s;
  }
  .dl-link:hover {
    background-color: #2D4A7A;
    color: #FFFFFF !important;
  }

  /* ── Hub page converter cards ── */
  .converter-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s, box-shadow 0.2s;
  }
  .converter-card:hover {
    border-color: #3B82F6;
    box-shadow: 0 2px 8px rgba(59,130,246,0.12);
  }
  .converter-card h3 {
    color: #1B2A4A !important;
    font-size: 1.05rem;
    margin: 0 0 0.3rem 0;
  }
  .converter-card p {
    color: #64748B !important;
    font-size: 0.85rem;
    margin: 0;
  }

  /* ── Footer ── */
  .hlc-footer {
    text-align: center; color: #94A3B8 !important;
    font-size: 0.78rem; margin-top: 3rem;
    padding-top: 1rem; border-top: 1px solid #E2E8F0;
  }
</style>
""",
        unsafe_allow_html=True,
    )


# ──────────────────────────────────────────────
#  Reusable UI Components
# ──────────────────────────────────────────────
def render_header(title: str, subtitle: str):
    """Render the branded navy header banner."""
    st.markdown(
        f"""
<div class="hlc-header">
    <h1>{title}</h1>
    <p>{subtitle}</p>
</div>
""",
        unsafe_allow_html=True,
    )


def render_footer():
    """Render the HLC footer."""
    st.markdown(
        '<div class="hlc-footer">Highline Commerce &middot; CSV Converter Suite</div>',
        unsafe_allow_html=True,
    )


def render_step(number: int):
    """Render a step badge."""
    st.markdown(
        f'<span class="step-badge">STEP {number}</span>',
        unsafe_allow_html=True,
    )


def render_field(label: str, desc: str):
    """Render a field label + description pair."""
    st.markdown(
        f'<p class="field-label">{label}</p>'
        f'<p class="field-desc">{desc}</p>',
        unsafe_allow_html=True,
    )


def render_download_button(csv_str: str, filename: str, instructions: str = ""):
    """
    Render a download button that works inside Notion iframes.
    Opens a new tab, creates a Blob there, and triggers the download.
    """
    b64 = base64.b64encode(csv_str.encode()).decode()

    instructions_html = ""
    if instructions:
        instructions_html = (
            f'<p style="color:#64748B;font-size:0.78rem;line-height:1.45;'
            f'margin:0.8rem 0 0 0;padding:0;">{instructions}</p>'
        )

    download_html = f"""
    <html><body style="margin:0;padding:0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;">
    <button id="dlBtn" style="
      display:flex; width:100%; padding:0.55rem 2rem;
      background-color:#1B2A4A; color:#FFFFFF;
      border:none; border-radius:8px; cursor:pointer;
      font-weight:600; font-size:0.95rem;
      font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
      align-items:center; justify-content:center;
      transition: background-color 0.2s;
      box-sizing:border-box;
    " onmouseover="this.style.backgroundColor='#2D4A7A'"
      onmouseout="this.style.backgroundColor='#1B2A4A'">
      Download CSV
    </button>
    {instructions_html}
    <script>
    var b64Data = '{b64}';
    var fname = '{filename}';
    document.getElementById('dlBtn').addEventListener('click', function() {{
      var w = window.open('', '_blank');
      if (w) {{
        w.document.write(
          '<html><head><title>Downloading ' + fname + '...</title></head>'
          + '<body style="font-family:sans-serif;display:flex;align-items:center;'
          + 'justify-content:center;height:100vh;margin:0;color:#64748B;">'
          + '<p>Your download should start automatically...</p>'
          + '<scr' + 'ipt>'
          + 'var raw = atob("' + b64Data + '");'
          + 'var blob = new Blob([raw], {{type:"text/csv;charset=utf-8;"}});'
          + 'var url = URL.createObjectURL(blob);'
          + 'var a = document.createElement("a");'
          + 'a.href = url; a.download = "' + fname + '";'
          + 'document.body.appendChild(a); a.click();'
          + 'URL.revokeObjectURL(url);'
          + 'setTimeout(function(){{ window.close(); }}, 2000);'
          + '</scr' + 'ipt></body></html>'
        );
        w.document.close();
      }}
    }});
    </script>
    </body></html>
    """
    height = 50 if not instructions else 120
    components.html(download_html, height=height)
