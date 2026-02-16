"""
Shopify → Packiyo PO Converter
Convert a Shopify inventory export into a Packiyo Purchase Order CSV.
"""
import streamlit as st
import pandas as pd
from datetime import date
import io

from shared import (
    inject_css,
    render_header,
    render_footer,
    render_step,
    render_field,
    render_download_button,
)

# ──────────────────────────────────────────────
#  Page Config
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Shopify → Packiyo PO | Highline Commerce",
    page_icon="📦",
    layout="centered",
)

inject_css()

# ──────────────────────────────────────────────
#  Constants
# ──────────────────────────────────────────────
EXPECTED_HEADERS = [
    "Handle", "Title", "Option1 Name", "Option1 Value",
    "Option2 Name", "Option2 Value", "Option3 Name", "Option3 Value",
    "SKU", "HS Code", "COO", "Location", "Bin name",
    "Incoming (not editable)", "Unavailable (not editable)",
    "Committed (not editable)", "Available (not editable)",
    "On hand (current)", "On hand (new)",
]

WAREHOUSE_OPTIONS = ["Atlanta Warehouse", "Ohio Warehouse", "NYC Warehouse"]


# ──────────────────────────────────────────────
#  Helper Functions
# ──────────────────────────────────────────────
def get_valid_locations(df: pd.DataFrame) -> list[str]:
    """Return Location values that have >= 1 numeric On hand (current) row."""
    locations: list[str] = []
    for loc in df["Location"].unique():
        subset = df.loc[df["Location"] == loc, "On hand (current)"]
        if pd.to_numeric(subset, errors="coerce").notna().any():
            locations.append(loc)
    return sorted(locations)


def transform(
    df: pd.DataFrame,
    po_name: str,
    warehouse: str,
    customer: str,
    locations: list[str],
    expected_date: date,
    tracking_number: str,
    tracking_url: str,
) -> pd.DataFrame:
    """Convert Shopify inventory rows → Packiyo PO rows."""

    # 1. Keep only rows at the selected locations
    mask = df["Location"].isin(locations)
    filtered = df.loc[mask].copy()

    # 2. Convert "On hand (current)" to numeric; "not stocked" → NaN → 0
    filtered["_qty"] = (
        pd.to_numeric(filtered["On hand (current)"], errors="coerce")
        .fillna(0)
        .astype(int)
    )

    # 3. Preserve the order of first SKU appearance
    sku_order = filtered["SKU"].drop_duplicates().tolist()

    # 4. Sum quantity per SKU across selected locations
    agg = filtered.groupby("SKU", sort=False)["_qty"].sum().reset_index()
    agg["SKU"] = pd.Categorical(agg["SKU"], categories=sku_order, ordered=True)
    agg = agg.sort_values("SKU").reset_index(drop=True)

    n = len(agg)
    date_str = expected_date.strftime("%m/%d/%Y") + " 12:00:00"

    return pd.DataFrame(
        {
            "purchase_order_number": [po_name] * n,
            "status": ["Pending"] * n,
            "warehouse": [warehouse] * n,
            "customer": [customer] * n,
            "supplier": [""] * n,
            "sku": agg["SKU"].tolist(),
            "quantity": agg["_qty"].tolist(),
            "quantity_sell_ahead": [""] * n,
            "ordered_at": [""] * n,
            "expected_at": [date_str] * n,
            "tracking_number": [tracking_number] * n,
            "tracking_url": [tracking_url] * n,
        }
    )


# ══════════════════════════════════════════════
#  UI
# ══════════════════════════════════════════════

render_header(
    "Shopify → Packiyo PO Converter",
    "Convert Shopify inventory exports into Packiyo Purchase Order format",
)

# ── Step 1 – Upload ──
render_step(1)
st.subheader("Upload Shopify Inventory CSV")
st.markdown(
    '<p class="field-desc">On your Shopify Store navigate to Products → Inventory '
    'and use the "Export" button in the top right corner</p>',
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader(
    "Drag and drop or browse for your Shopify inventory export",
    type=["csv"],
    label_visibility="collapsed",
)

if uploaded_file is not None:
    # Read CSV
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as exc:
        st.error(f"Could not read the file: {exc}")
        st.stop()

    # ── Header validation ──
    actual = list(df.columns)
    missing = [h for h in EXPECTED_HEADERS if h not in actual]
    extra = [h for h in actual if h not in EXPECTED_HEADERS]

    if missing or extra:
        st.error("CSV headers do not match the expected Shopify inventory format.")
        if missing:
            st.markdown(f"**Missing columns:** {', '.join(missing)}")
        if extra:
            st.markdown(f"**Unexpected columns:** {', '.join(extra)}")
        st.stop()

    st.success(f"Headers validated — {len(df):,} rows loaded")

    # ── Valid locations ──
    valid_locations = get_valid_locations(df)
    if not valid_locations:
        st.error("No locations with numeric inventory values were found in this file.")
        st.stop()

    # ── Step 2 – PO Details ──
    st.divider()
    render_step(2)
    st.subheader("Purchase Order Details")

    with st.form("po_form"):
        col1, col2 = st.columns(2)

        with col1:
            render_field("Purchase Order Name", "The Name of This Purchase Order")
            po_name = st.text_input(
                "Purchase Order Name",
                placeholder="e.g. PNY_PO_0001",
                label_visibility="collapsed",
            )

            render_field("Warehouse", "HLC Location This PO is Headed To")
            warehouse = st.selectbox(
                "Warehouse",
                WAREHOUSE_OPTIONS,
                label_visibility="collapsed",
            )

            render_field("Customer", "Your Brand Name — Must Match Brand Name in Packiyo")
            customer = st.text_input(
                "Customer",
                placeholder="e.g. Phillips NYC",
                label_visibility="collapsed",
            )

            render_field(
                "Location to Pull From",
                "What Shopify Inventory Locations To Pull Inventory From",
            )
            locations_selected = st.multiselect(
                "Location to Pull From",
                valid_locations,
                label_visibility="collapsed",
            )

        with col2:
            render_field("Expected Arrival", "Date PO is Expected to Arrive at Warehouse")
            expected_date = st.date_input(
                "Expected Arrival",
                label_visibility="collapsed",
            )

            render_field("PO Tracking Number", "Tracking Number for PO Shipment")
            tracking_number = st.text_input(
                "PO Tracking Number",
                placeholder="e.g. 1000001112",
                label_visibility="collapsed",
            )

            render_field("PO Tracking URL", "Link to Tracking for PO Delivery")
            tracking_url = st.text_input(
                "PO Tracking URL",
                placeholder="e.g. https://track.example.com/...",
                label_visibility="collapsed",
            )

        submitted = st.form_submit_button("Generate Purchase Order CSV")

    # ── Process ──
    if submitted:
        errors = []
        if not po_name.strip():
            errors.append("Purchase Order Name is required.")
        if not customer.strip():
            errors.append("Customer is required.")
        if not locations_selected:
            errors.append("Select at least one Location to Pull From.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            output_df = transform(
                df,
                po_name.strip(),
                warehouse,
                customer.strip(),
                locations_selected,
                expected_date,
                tracking_number.strip(),
                tracking_url.strip(),
            )

            # ── Step 3 – Preview & Download ──
            st.divider()
            render_step(3)
            st.subheader("Preview & Download")

            total_units = int(output_df["quantity"].sum())
            st.markdown(
                f'<div class="info-box">'
                f"<strong>{len(output_df)}</strong> unique SKUs &nbsp;·&nbsp; "
                f"<strong>{total_units:,}</strong> total units &nbsp;·&nbsp; "
                f"Warehouse: <strong>{warehouse}</strong>"
                f"</div>",
                unsafe_allow_html=True,
            )

            st.dataframe(output_df, use_container_width=True, hide_index=True)

            # CSV download (iframe-compatible)
            buf = io.StringIO()
            output_df.to_csv(buf, index=False)

            render_download_button(
                csv_str=buf.getvalue(),
                filename=f"{po_name.strip()}_packiyo_po.csv",
                instructions=(
                    "Please review the contents of the spreadsheet before "
                    "importing into Packiyo. In Packiyo, navigate to "
                    "Inbound → Purchase Orders → Import and upload this CSV."
                ),
            )

render_footer()
