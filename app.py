import streamlit as st
from database import vector_search
from llm import get_embedding
import pandas as pd

st.title("Talus - Profile Search")

# --- Sidebar settings ---
with st.sidebar:
    st.header("Settings")
    max_profiles = st.number_input(
        "Number of profiles to fetch",
        min_value=1,
        max_value=100,
        value=10,
        step=1,
    )
    if "max_profiles" not in st.session_state and max_profiles:
        st.session_state.max_profiles = max_profiles

# --- Main search UI ---
col1, col2 = st.columns([4, 1])

with col1:
    query = st.text_input(
        label="Search",
        placeholder="Type your query...",
        label_visibility="collapsed",
    )

with col2:
    search_clicked = st.button("Search")

# --- Search & display profiles ---
if search_clicked and query:
    with st.spinner("Searching profiles..."):
        # 1️⃣ Create query embedding
        try:
            vector_to_search = get_embedding(query)
        except Exception as e:
            st.error(f"Failed to create embedding: {e}")
            st.stop()

        # 2️⃣ Vector search
        try:
            profiles = vector_search(vector_to_search, limit=st.session_state.max_profiles)
        except Exception as e:
            st.error(f"Vector search failed: {e}")
            st.stop()

    if not profiles:
        st.info("No profiles found for this query.")
    else:
        # 3️⃣ Build summary table for quick scanning
        summary_rows = []
        for idx, doc in enumerate(profiles, start=1):
            metadata = doc.get("metadata", {})
            summary_rows.append({
                "#": idx,
                "Name": metadata.get("name", ""),
                "Email": metadata.get("email", ""),
                "Location": metadata.get("location", ""),
                "Experience": metadata.get("years_of_experience", ""),
                "Score": round(doc.get("score", 0), 4),
                "Embedding Type": doc.get("embedding_type", "")
            })

        df_summary = pd.DataFrame(summary_rows)
        st.subheader("Profiles Overview")
        st.table(df_summary)

        # 4️⃣ Display detailed profiles in expandable cards
        st.subheader("Detailed Profiles")
        for idx, doc in enumerate(profiles, start=1):
            metadata = doc.get("metadata", {})
            embedding_type = doc.get("embedding_type", "N/A")
            with st.expander(f"{idx}. {metadata.get('name', 'N/A')} ({metadata.get('email', 'N/A')}) - {embedding_type}"):
                st.write(f"**Embedding Type:** {embedding_type}")
                st.write(f"**Location:** {metadata.get('location', 'N/A')}")
                st.write(f"**Years of Experience:** {metadata.get('years_of_experience', 'N/A')}")
                st.write(f"**Languages:** {metadata.get('languages', 'N/A')}")
                score = doc.get("score", 0)
                if score > 0.9:
                    st.success(f"**Score:** {round(score,4)}")
                else:
                    st.info(f"**Score:** {round(score,4)}")

                # Tags
                tags = []
                if metadata.get("has_reviews"): tags.append("Reviews ✅")
                if metadata.get("has_endorsements"): tags.append("Endorsements ✅")
                if tags:
                    st.write("**Tags:** " + ", ".join(tags))

                # Full details
                st.write(f"**Preferred Working Hours:** {metadata.get('preferred_working_hours', 'N/A')}")
                st.write(f"**Ways of Working:** {metadata.get('ways_of_working', 'N/A')}")
                st.write(f"**Permanent Employment:** {metadata.get('permanent_employment', 'N/A')}")
                st.write(f"**Registration Date:** {metadata.get('registration_date', 'N/A')}")
                st.write(f"**About Me:** {metadata.get('about_me', 'N/A')}")
                st.write(f"**Areas of Expertise:** {metadata.get('areas_of_expertise', 'N/A')}")
                st.write(f"**Therapy Areas:** {metadata.get('therapy_areas', 'N/A')}")
                st.write(f"**Projects:** {metadata.get('projects', 'N/A')}")
                st.write(f"**Education:** {metadata.get('education', 'N/A')}")
                st.write(f"**Experience:** {metadata.get('experience', 'N/A')}")
                st.write(f"**Endorsements:** {metadata.get('endorsements', 'N/A')}")
                st.write(f"**Reviews:** {metadata.get('reviews', 'N/A')}")
