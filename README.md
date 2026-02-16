# Highline Commerce — CSV Converter Suite

A multi-page Streamlit app that converts CSV exports between e-commerce platforms. Built for Highline Commerce clients and designed to be embedded in Notion pages.

## Available Converters

**Shopify → Packiyo PO** — Upload a Shopify inventory export, fill in purchase order details (warehouse, customer, tracking info, etc.), and download a formatted CSV ready to import into Packiyo.

## Project Structure

```
shopify-to-packiyo/
├── .streamlit/
│   └── config.toml                     # Forces light theme + HLC brand colors
├── app.py                              # Hub page — converter directory
├── shared.py                           # Shared CSS, components, and helpers
├── requirements.txt                    # Python dependencies
├── README.md
└── pages/
    └── 1_Shopify_to_Packiyo_PO.py     # Shopify → Packiyo PO converter
```

## Setup

### Local Development

```bash
pip install -r requirements.txt
streamlit run app.py
```

The hub page will open at `http://localhost:8501`. Individual converters are available at their own URLs (e.g. `http://localhost:8501/Shopify_to_Packiyo_PO`).

### Deploy to Streamlit Community Cloud

1. Push this repo to GitHub (public repo required for free tier).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select the repo, and set the main file to `app.py`.
4. Deploy. The app will be available at `https://<your-app>.streamlit.app`.

### Embed in Notion

Use a Notion **Embed block** (`/embed`) and paste the direct URL of the converter page:

```
https://<your-app>.streamlit.app/Shopify_to_Packiyo_PO
```

This embeds just the converter (not the hub), so clients see a focused, single-purpose tool.

## Adding a New Converter

1. Create a new file in `pages/`, e.g. `pages/2_My_New_Converter.py`.
2. Import shared helpers at the top of the file:
   ```python
   from shared import inject_css, render_header, render_footer, render_step, render_field, render_download_button
   ```
3. Call `inject_css()` after `st.set_page_config(...)` to apply HLC branding.
4. Use `render_header()`, `render_step()`, `render_field()`, `render_download_button()`, and `render_footer()` to keep the UI consistent.
5. Add a converter card link in `app.py` so it appears on the hub page.

### Shared Components Reference

| Function | Purpose |
|---|---|
| `inject_css()` | Inject full HLC brand stylesheet |
| `render_header(title, subtitle)` | Navy gradient banner |
| `render_footer()` | HLC branded footer |
| `render_step(number)` | Numbered step badge (e.g. STEP 1) |
| `render_field(label, desc)` | Field label with grey description text |
| `render_download_button(csv_str, filename, instructions)` | Download button that works inside Notion iframes |

## Notes

- The download button uses a `window.open` approach with an in-page Blob to bypass Notion's iframe sandbox restrictions on file downloads.
- The `.streamlit/config.toml` forces light theme to prevent dark-mode rendering issues when embedded in Notion.
- The app uses targeted CSS selectors to avoid overriding white text on dark-background elements (header, step badges, file uploader drop zone).
