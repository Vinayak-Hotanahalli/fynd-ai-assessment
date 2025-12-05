import streamlit as st
import pandas as pd
import altair as alt

from llm_utils import (
    call_gemini,
    build_user_reply_prompt,
    build_summary_and_actions_prompt,
)
from storage import init_storage, append_submission, load_submissions


def main():
    st.set_page_config(
        page_title="AI Feedback System",
        page_icon="⭐",
        layout="wide",
    )

    # make sure folder and csv exist
    init_storage()

    st.sidebar.title("AI Feedback System")
    page = st.sidebar.radio("Go to", ["User Dashboard", "Admin Dashboard"])

    if page == "User Dashboard":
        render_user_dashboard()
    else:
        render_admin_dashboard()


def render_user_dashboard():
    st.title("User Dashboard ⭐")
    st.write("Give your feedback and let the AI reply back.")

    # simple form for user
    with st.form(key="user_feedback_form"):
        rating = st.slider("Your rating (1 = worst, 5 = best)", 1, 5, 5)
        review = st.text_area("Your review", height=150, placeholder="Type your feedback here...")
        submitted = st.form_submit_button("Submit")

    if submitted:
        if not review.strip():
            st.warning("Please write something before submitting.")
            return

        # call ai stuff
        with st.spinner("AI is thinking..."):
            user_prompt = build_user_reply_prompt(rating, review)
            ai_reply = call_gemini(user_prompt)

            admin_prompt = build_summary_and_actions_prompt(rating, review)
            summary_actions_text = call_gemini(admin_prompt)

        # split for summary + actions
        ai_summary, ai_actions = split_summary_actions(summary_actions_text)

        # save into csv
        append_submission(rating, review, ai_reply, ai_summary, ai_actions)

        st.success("Thanks! Your feedback is saved.")
        st.subheader("AI Response")
        st.write(ai_reply)


def split_summary_actions(full_text: str):
    """
    just splitting the AI output into two parts:
    1) summary
    2) actions
    """
    summary = ""
    actions = ""

    if "Recommended actions:" in full_text:
        parts = full_text.split("Recommended actions:", 1)
        summary = parts[0].strip()
        actions = "Recommended actions:" + parts[1].strip()
    else:
        # if format breaks, treat whole thing as summary
        summary = full_text.strip()

    return summary, actions


def render_admin_dashboard():
    st.title("Admin Dashboard 📊")
    st.write("View all feedback + AI generated insights.")

    df = load_submissions()
    if df.empty:
        st.info("No feedback yet. Ask someone to try the User Dashboard.")
        return

    st.subheader("All Submissions")
    st.dataframe(df, use_container_width=True)

    st.subheader("Analytics")

    col1, col2 = st.columns(2)

    # left side metrics
    with col1:
        avg_rating = df["rating"].mean()
        total_reviews = len(df)

        st.metric("Average Rating", f"{avg_rating:.2f}")
        st.metric("Total Reviews", total_reviews)

    # simple bar chart for rating count
    with col2:
        rating_counts = df["rating"].value_counts().reset_index()
        rating_counts.columns = ["rating", "count"]
        rating_counts = rating_counts.sort_values("rating")

        chart = (
            alt.Chart(rating_counts)
            .mark_bar()
            .encode(
                x=alt.X("rating:O", title="Rating"),
                y=alt.Y("count:Q", title="Number of Reviews"),
                tooltip=["rating", "count"],
            )
        )
        st.altair_chart(chart, use_container_width=True)

    # rating filter
    st.subheader("Filter by Rating")
    available_ratings = sorted(df["rating"].unique())
    selected_ratings = st.multiselect(
        "Choose rating(s)",
        options=available_ratings,
        default=available_ratings,
    )

    filtered_df = df[df["rating"].isin(selected_ratings)]
    st.write(f"Showing {len(filtered_df)} review(s)")

    st.dataframe(filtered_df, use_container_width=True)

    # detailed expanders
    st.subheader("Detailed View")
    for _, row in filtered_df.iterrows():
        header = f"{row['timestamp']} — {row['rating']}⭐"
        with st.expander(header):
            st.markdown(f"**User review:** {row['review']}")
            st.markdown(f"**AI reply:** {row['ai_reply']}")
            st.markdown(f"**AI summary:** {row['ai_summary']}")
            st.markdown(f"**AI recommended actions:**\n\n{row['ai_actions']}")


if __name__ == "__main__":
    main()
