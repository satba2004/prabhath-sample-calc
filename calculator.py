import streamlit as st


def calculate(first, operator, second):
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        return first / second
    raise ValueError("Unknown operator")


def clear_inputs():
    state = st.session_state
    state["was_empty"] = (
        state["first"] is None and state["second"] is None and state["operator"] == "+"
    )
    state["first"] = None
    state["second"] = None
    state["operator"] = "+"


st.title("Arithmetic Calculator")

try:
    auth = st.secrets.get("auth", {})
except FileNotFoundError:
    auth = {}
google = auth.get("google", {})
if not (
    auth.get("redirect_uri")
    and auth.get("cookie_secret")
    and google.get("client_id")
    and google.get("client_secret")
    and google.get("server_metadata_url")
):
    st.error("Google sign-in is unavailable. Check the Streamlit secrets setup in README.md.")
    st.stop()

if not st.user.is_logged_in:
    if st.button("Sign in with Google", type="primary"):
        st.login("google")
    st.stop()

if st.sidebar.button("Sign out"):
    st.logout()
    st.stop()

with st.form("calculator"):
    first = st.number_input("First number", value=None, key="first")
    operator = st.selectbox("Operator", ["+", "-", "*", "/"], key="operator")
    second = st.number_input("Second number", value=None, key="second")
    calculate_col, clear_col = st.columns(2)
    with calculate_col:
        submitted = st.form_submit_button("Calculate")
    with clear_col:
        cleared = st.form_submit_button("Clear", on_click=clear_inputs)

if cleared and st.session_state["was_empty"]:
    st.info("Nothing to clear. Please enter values to calculate")
elif submitted:
    if first is None or second is None:
        st.warning("Enter both numbers.")
    else:
        try:
            result = calculate(first, operator, second)
            st.success(f"Result: {result:.12g}")
        except ZeroDivisionError:
            st.error("Cannot divide by zero.")
