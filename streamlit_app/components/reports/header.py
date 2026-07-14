"""
==========================================================
Database Reports Header
==========================================================
Project : Chicago Crime Analytics
==========================================================
"""

import streamlit as st


def show_reports_header():
    """
    Display the header section for the Database Reports page.
    """

    st.title("🗄️ Database Reports")

    st.caption(
        "Execute predefined SQL reports and explore crime statistics "
        "directly from the Sqllite database."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "📊 **15+ Reports**\n\n"
            "Ready-to-use SQL queries."
        )

    with col2:
        st.success(
            "⚡ **Live Database**\n\n"
            "Connected to SQLlite."
        )

    with col3:
        st.warning(
            "📁 **Export Ready**\n\n"
            "CSV • Excel • PDF"
        )

    st.divider()