import streamlit as st
import json
import random
import string
import hashlib
from pathlib import Path

class BankApp:
    database = "data.json"
    
    @staticmethod
    def load_data():
        try:
            if Path(BankApp.database).exists():
                with open(BankApp.database) as fs:
                    return json.load(fs)
            else:
                return []
        except:
            return []
    
    @staticmethod
    def save_data(data):
        with open(BankApp.database, "w") as fs:
            json.dump(data, fs, indent=2)
    
    @staticmethod
    def hash_pin(pin):
        return hashlib.sha256(pin.encode()).hexdigest()
    
    @staticmethod
    def generate_account():
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*()_", k=1)
        id_list = alpha + num + spchar
        random.shuffle(id_list)
        return "".join(id_list)
    
    @staticmethod
    def find_user(data, account_no, pin):
        pin_hash = BankApp.hash_pin(pin)
        for user in data:
            if user['account_no'] == account_no and user['pin'] == pin_hash:
                return user
        return None

def main():
    st.set_page_config(page_title="Banking System", page_icon="🏦", layout="centered")
    
    st.title("🏦 Banking Management System")
    st.markdown("---")
    
    menu = ["🏠 Home", "➕ Create Account", "💰 Deposit", "💸 Withdraw", "📋 View Details", "✏️ Update Details", "🗑️ Delete Account"]
    choice = st.sidebar.selectbox("Menu", menu)
    
    data = BankApp.load_data()
    
    if choice == "🏠 Home":
        st.subheader("Welcome to the Banking System")
        st.info("Please select an option from the sidebar to get started.")
        st.markdown("### Available Services:")
        st.write("- Create new account")
        st.write("- Deposit money")
        st.write("- Withdraw money")
        st.write("- View account details")
        st.write("- Update account information")
        st.write("- Delete account")
        
        if len(data) > 0:
            st.markdown("---")
            st.success(f"Total Accounts: {len(data)}")
    
    elif choice == "➕ Create Account":
        st.subheader("Create New Account")
        
        with st.form("create_form"):
            name = st.text_input("Full Name")
            age = st.number_input("Age", min_value=1, max_value=120, step=1)
            email = st.text_input("Email")
            pin = st.text_input("4-Digit PIN", type="password")
            submit = st.form_submit_button("Create Account")
            
            if submit:
                if age < 18:
                    st.error("Sorry, you must be 18 or older to open an account.")
                elif len(pin) != 4 or not pin.isdigit():
                    st.error("PIN must be exactly 4 digits!")
                elif not name or not email:
                    st.error("Please fill all fields!")
                else:
                    account_no = BankApp.generate_account()
                    new_account = {
                        "name": name,
                        "age": age,
                        "email": email,
                        "pin": BankApp.hash_pin(pin),
                        "account_no": account_no,
                        "balance": 0
                    }
                    data.append(new_account)
                    BankApp.save_data(data)
                    st.success("Account created successfully! ✅")
                    st.info(f"**Your Account Number: {account_no}**")
                    st.warning("⚠️ Please remember your account number!")
                    st.balloons()
    
    elif choice == "💰 Deposit":
        st.subheader("Deposit Money")
        
        with st.form("deposit_form"):
            account_no = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            amount = st.number_input("Amount to Deposit", min_value=1, max_value=10000, step=1)
            submit = st.form_submit_button("Deposit")
            
            if submit:
                user = BankApp.find_user(data, account_no, pin)
                if user is None:
                    st.error("Invalid account number or PIN!")
                else:
                    user['balance'] += amount
                    BankApp.save_data(data)
                    st.success(f"₹{amount} deposited successfully! ✅")
                    st.info(f"New Balance: ₹{user['balance']}")
    
    elif choice == "💸 Withdraw":
        st.subheader("Withdraw Money")
        
        with st.form("withdraw_form"):
            account_no = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            amount = st.number_input("Amount to Withdraw", min_value=1, step=1)
            submit = st.form_submit_button("Withdraw")
            
            if submit:
                user = BankApp.find_user(data, account_no, pin)
                if user is None:
                    st.error("Invalid account number or PIN!")
                elif user['balance'] < amount:
                    st.error("Insufficient balance!")
                else:
                    user['balance'] -= amount
                    BankApp.save_data(data)
                    st.success(f"₹{amount} withdrawn successfully! ✅")
                    st.info(f"Remaining Balance: ₹{user['balance']}")
    
    elif choice == "📋 View Details":
        st.subheader("Account Details")
        
        with st.form("view_form"):
            account_no = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            submit = st.form_submit_button("View Details")
            
            if submit:
                user = BankApp.find_user(data, account_no, pin)
                if user is None:
                    st.error("Invalid account number or PIN!")
                else:
                    st.success("Account Found! ✅")
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write("**Name:**", user['name'])
                        st.write("**Age:**", user['age'])
                        st.write("**Email:**", user['email'])
                    with col2:
                        st.write("**Account No:**", user['account_no'])
                        st.write("**Balance:**", f"₹{user['balance']}")
    
    elif choice == "✏️ Update Details":
        st.subheader("Update Account Details")
        
        with st.form("update_form"):
            account_no = st.text_input("Account Number")
            pin = st.text_input("Current PIN", type="password")
            
            st.markdown("**New Details** (leave blank to keep current)")
            new_name = st.text_input("New Name")
            new_email = st.text_input("New Email")
            new_pin = st.text_input("New PIN (4 digits)", type="password")
            submit = st.form_submit_button("Update")
            
            if submit:
                user = BankApp.find_user(data, account_no, pin)
                if user is None:
                    st.error("Invalid account number or PIN!")
                else:
                    if new_name:
                        user['name'] = new_name
                    if new_email:
                        user['email'] = new_email
                    if new_pin:
                        if len(new_pin) == 4 and new_pin.isdigit():
                            user['pin'] = BankApp.hash_pin(new_pin)
                        else:
                            st.error("New PIN must be exactly 4 digits!")
                            st.stop()
                    
                    BankApp.save_data(data)
                    st.success("Account updated successfully! ✅")
    
    elif choice == "🗑️ Delete Account":
        st.subheader("Delete Account")
        st.warning("⚠️ This action cannot be undone!")
        
        with st.form("delete_form"):
            account_no = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            confirm = st.checkbox("I confirm I want to delete this account")
            submit = st.form_submit_button("Delete Account")
            
            if submit:
                if not confirm:
                    st.error("Please confirm deletion by checking the box!")
                else:
                    user = BankApp.find_user(data, account_no, pin)
                    if user is None:
                        st.error("Invalid account number or PIN!")
                    else:
                        data.remove(user)
                        BankApp.save_data(data)
                        st.success("Account deleted successfully! ✅")

if __name__ == "__main__":
    main()