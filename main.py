import streamlit as st

def page2():
    st.title("Second page")

pg = st.navigation([
    st.Page("Landing page.py", title="Landing page", icon="🔥"),
    st.Page("Page 1.py", title="Page 1", icon="🔥"),
    st.Page("Page 2.py", title="Page 2", icon=":material/favorite:"),
    st.Page("Page 3.py", title="Page 3", icon=":material/favorite:"),
    st.Page(
        "https://docs.streamlit.io",
        title="Streamlit Docs",
        icon=":material/open_in_new:"
    ),
])
pg.run()