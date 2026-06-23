import streamlit as st
import math

from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


# ---------------------
# PAGE
# ---------------------

st.set_page_config(
    page_title="Tile Quote Generator",
    page_icon="🧱"
)

st.title(
    "🧱 Tile Quote Generator"
)

st.write(
    "Generate tile estimates instantly."
)


# ---------------------
# INPUTS
# ---------------------

room_length = st.number_input(
    "Room Length (feet)",
    min_value=1.0
)

room_width = st.number_input(
    "Room Width (feet)",
    min_value=1.0
)

tile_length = st.number_input(
    "Tile Length (feet)",
    min_value=0.1
)

tile_width = st.number_input(
    "Tile Width (feet)",
    min_value=0.1
)

tile_price = st.number_input(
    "Price per Tile ₹",
    min_value=1
)

tiles_per_box = st.number_input(
    "Tiles per Box",
    min_value=1,
    value=4
)

waste_percent = st.slider(
    "Extra Wastage %",
    min_value=0,
    max_value=15,
    value=7
)


# ---------------------
# CALCULATE
# ---------------------

if st.button(
    "Generate Quote"
):

    room_area = (
        room_length
        * room_width
    )

    tile_area = (
        tile_length
        * tile_width
    )

    tiles_needed = math.ceil(
        room_area
        / tile_area
    )

    waste_tiles = math.ceil(
        tiles_needed
        * waste_percent
        / 100
    )

    final_tiles = (
        tiles_needed
        + waste_tiles
    )

    boxes = math.ceil(
        final_tiles
        / tiles_per_box
    )

    total = (
        final_tiles
        * tile_price
    )

    st.success(
        "Quotation Generated ✅"
    )

    st.subheader(
        "Estimate"
    )

    st.write(
        f"Room Area: {room_area:.1f} sq ft"
    )

    st.write(
        f"Tiles Needed: {tiles_needed}"
    )

    st.write(
        f"Wastage Added: {waste_tiles}"
    )

    st.write(
        f"Final Tiles Required: {final_tiles}"
    )

    st.write(
        f"Boxes Required: {boxes}"
    )

    st.write(
        f"Estimated Cost: ₹{total}"
    )


    # ---------------------
    # PDF GENERATION
    # ---------------------

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "Tile Quotation",
            styles["Title"]
        )
    )

    story.append(
        Spacer(
            1,
            20
        )
    )

    content = f"""
Room Area:
{room_area:.1f} sq ft

Tiles Needed:
{tiles_needed}

Extra Wastage:
{waste_tiles}

Final Tiles:
{final_tiles}

Boxes Required:
{boxes}

Estimated Cost:
₹{total}
"""

    story.append(
        Paragraph(
            content.replace(
                "\n",
                "<br/>"
            ),
            styles["BodyText"]
        )
    )

    doc.build(
        story
    )

    pdf = buffer.getvalue()

    st.download_button(
        label="⬇ Download PDF Quote",
        data=pdf,
        file_name="tile_quotation.pdf",
        mime="application/pdf"
    )