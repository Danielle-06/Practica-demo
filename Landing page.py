import pandas as pd
import streamlit as st

st.title("test")

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "view": ["Open Page 1", "Open Page 2", "Open Page 3"],
    "Age": [25, 32, 45],
    "Score": [85, 90, 78],
}
df = pd.DataFrame(data)

# Map each Name to its target page file
PAGE_MAP = {
    "Alice": "Page 1.py",
    "Bob": "Page 2.py",
    "Charlie": "Page 3.py",
}

# Filterable dataframe (reset_index ensures row numbers match ButtonColumnClickState.row)
selected_names = st.multiselect("Filter by Name", options=df["Name"], default=df["Name"])
filtered_df = df[df["Name"].isin(selected_names)].reset_index(drop=True)


def handle_view(current_df):
    click = st.session_state.get("view_click")
    if click is not None:
        chosen_name = current_df.iloc[click.row]["Name"]
        st.session_state["target_page"] = PAGE_MAP[chosen_name]


st.dataframe(
    filtered_df,
    column_config={
        "Name": st.column_config.ButtonColumn(
            type="secondary",
            on_click=handle_view,
            args=(filtered_df,),
            key="view_click",
        ),
    },
    hide_index=True,
)

# Perform the page switch cleanly in the main script run
if "target_page" in st.session_state:
    page = st.session_state.pop("target_page")
    st.switch_page(page)

