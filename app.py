import json
import os
import random
import string

import streamlit as st

DB_FILE = "data.json"
MAX_DEPOSIT = 10000

st.set_page_config(page_title="Pocket Bank", page_icon="🏦", layout="centered")

# ---------- Styling ----------
st.markdown(
    """
    <style>
    .block-container { max-width: 760px; padding-top: 2rem; }
    h1, h2, h3 { letter-spacing: -0.01em; }
    .acct-card {
        background: linear-gradient(135deg, #14353a 0%, #1f5f5b 100%);
        color: #f3f7f5; border-radius: 18px; padding: 1.4rem 1.6rem;
        margin: .5rem 0 1rem 0;
    }
    .acct-card .label { opacity: .7; font-size: .8rem; }
    .acct-card .num { font-size: 1.25rem; font-family: ui-monospace, Menlo, monospace; }
    .acct-card .bal { font-size: 2.2rem; font-weight: 700; margin-top: .4rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Data layer ----------
def load_data():
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r") as fs:
            return json.load(fs)
    except (json.JSONDecodeError, OSError):
        return []


def save_data(data):
    with open(DB_FILE, "w") as fs:
        json.dump(data, fs, indent=2)


def generate_account(existing):
    while True:
        chars = (
            random.choices(string.digits, k=3)
            + random.choices(string.ascii_letters, k=2)
            + random.choices("!@#$%^&*()_", k=1)
        )
        random.shuffle(chars)
        acc = "".join(chars)
        if acc not in {u["accountNo"] for u in existing}:
            return acc


def find_user(data, account_no, pin):
    for u in data:
        if u["accountNo"] == account_no.strip() and str(u["pin"]) == str(pin).strip():
            return u
    return None


def login_fields(key):
    c1, c2 = st.columns(2)
    acc = c1.text_input("Account number", key=f"{key}_acc")
    pin = c2.text_input("PIN", type="password", max_chars=4, key=f"{key}_pin")
    return acc, pin


def pin_valid(pin):
    return pin.isdigit() and len(pin) == 4


# ---------- Pages ----------
def page_create():
    st.subheader("Open a new account")
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Full name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        phone = c2.text_input("Phone number")
        email = st.text_input("Email")
        pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create account", type="primary")

    if not submitted:
        return

    if not name.strip():
        st.error("Please enter your name.")
    elif age < 18:
        st.error("You must be at least 18 years old to open an account.")
    elif not phone.strip().isdigit():
        st.error("Phone number should contain digits only.")
    elif "@" not in email:
        st.error("Please enter a valid email address.")
    elif not pin_valid(pin):
        st.error("PIN must be exactly 4 digits.")
    else:
        data = load_data()
        info = {
            "name": name.strip(),
            "age": int(age),
            "Phone": int(phone),
            "email": email.strip(),
            "pin": int(pin),
            "accountNo": generate_account(data),
            "balance": 0,
        }
        data.append(info)
        save_data(data)
        st.success("Account created. Save your account number — you'll need it to log in.")
        st.code(info["accountNo"], language=None)
        st.balloons()


def page_deposit():
    st.subheader("Deposit money")
    acc, pin = login_fields("dep")
    amount = st.number_input(
        f"Amount (max {MAX_DEPOSIT:,} per deposit)", min_value=0, step=100, key="dep_amt"
    )
    if st.button("Deposit", type="primary"):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            st.error("No account matches that number and PIN.")
        elif amount <= 0:
            st.warning("Enter an amount greater than 0.")
        elif amount > MAX_DEPOSIT:
            st.error(f"Deposits are limited to {MAX_DEPOSIT:,} at a time.")
        else:
            user["balance"] += int(amount)
            save_data(data)
            st.success(f"Deposited {int(amount):,}. New balance: {user['balance']:,}")


def page_withdraw():
    st.subheader("Withdraw money")
    acc, pin = login_fields("wd")
    amount = st.number_input("Amount", min_value=0, step=100, key="wd_amt")
    if st.button("Withdraw", type="primary"):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            st.error("No account matches that number and PIN.")
        elif amount <= 0:
            st.warning("Enter an amount greater than 0.")
        elif user["balance"] < amount:
            st.error(f"Insufficient funds. Your balance is {user['balance']:,}.")
        else:
            user["balance"] -= int(amount)
            save_data(data)
            st.success(f"Withdrew {int(amount):,}. New balance: {user['balance']:,}")


def page_details():
    st.subheader("Account details")
    acc, pin = login_fields("det")
    if st.button("Show details", type="primary"):
        user = find_user(load_data(), acc, pin)
        if not user:
            st.error("No account matches that number and PIN.")
            return
        st.markdown(
            f"""
            <div class="acct-card">
              <div class="label">Account holder</div>
              <div style="font-size:1.2rem;font-weight:600">{user['name']}</div>
              <div class="label" style="margin-top:.8rem">Account number</div>
              <div class="num">{user['accountNo']}</div>
              <div class="bal">{user['balance']:,}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        c1.metric("Age", user["age"])
        c2.metric("Phone", user["Phone"])
        c3.metric("Email", user["email"])


def page_update():
    st.subheader("Update details")
    st.caption("Account number and balance can't be changed. Leave a field empty to keep it.")
    acc, pin = login_fields("upd")
    with st.form("update_form"):
        name = st.text_input("New name")
        c1, c2 = st.columns(2)
        age = c1.text_input("New age")
        phone = c2.text_input("New phone")
        email = st.text_input("New email")
        new_pin = st.text_input("New 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Save changes", type="primary")

    if not submitted:
        return

    data = load_data()
    user = find_user(data, acc, pin)
    if not user:
        st.error("No account matches that number and PIN.")
        return

    if age and (not age.isdigit() or int(age) < 18):
        st.error("Age must be a number, 18 or above.")
        return
    if phone and not phone.isdigit():
        st.error("Phone number should contain digits only.")
        return
    if email and "@" not in email:
        st.error("Please enter a valid email address.")
        return
    if new_pin and not pin_valid(new_pin):
        st.error("PIN must be exactly 4 digits.")
        return

    if name.strip():
        user["name"] = name.strip()
    if age:
        user["age"] = int(age)
    if phone:
        user["Phone"] = int(phone)
    if email:
        user["email"] = email.strip()
    if new_pin:
        user["pin"] = int(new_pin)

    save_data(data)
    st.success("Details updated.")


def page_delete():
    st.subheader("Delete account")
    st.warning("This permanently removes your account and balance.")
    acc, pin = login_fields("del")
    confirm = st.checkbox("I understand this can't be undone")
    if st.button("Delete my account", type="primary", disabled=not confirm):
        data = load_data()
        user = find_user(data, acc, pin)
        if not user:
            st.error("No account matches that number and PIN.")
        else:
            data.remove(user)
            save_data(data)
            st.success("Account deleted.")


# ---------- App shell ----------
st.title("🏦 Pocket Bank")
st.caption("A small demo bank built with Python and Streamlit. Please don't enter real personal data.")

PAGES = {
    "Open account": page_create,
    "Deposit": page_deposit,
    "Withdraw": page_withdraw,
    "My details": page_details,
    "Update details": page_update,
    "Delete account": page_delete,
}

choice = st.sidebar.radio("What would you like to do?", list(PAGES.keys()))
st.sidebar.markdown("---")
st.sidebar.caption(f"Accounts in demo: {len(load_data())}")

PAGES[choice]()