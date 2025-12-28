import random as r
import streamlit as st

if "accounts" not in st.session_state:
    st.session_state.accounts = []



class Main:
    def __init__(self,account_holder,pin,ini_amount):
        self.account_holder = account_holder
        self.account_number = r.randint(1000,9999)
        self.pin = pin
        self.ini_amount = ini_amount

    def display_data(self):
        return f"His Account has Created {self.account_holder}"
    
    def get_account(self,account_num):
        self.account_num = account_num
        # return self.__ini_amount
        

    def deposit_amount(self,new_amount):
        self.ini_amount += new_amount

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Invalid amount"

        if amount > self.ini_amount:
            return False, "Insufficient balance"

        self.ini_amount -= amount
        return True, self.ini_amount
    
    # def delete_account(self):
    #     self.account_holder = ''
    #     self.pin = 0
    #     self.account_num = 0
    #     self.ini_amount = 0












st.sidebar.title("Controls")

menu = st.sidebar.selectbox(
    "Select an option",
    [   
        "Creat a Account",
        "Deposit Amount",
        "Withdraw Amount",
        "Get Account",
        "Show Account",
        "Delete Account"
        
    ]
)

# Display selected option in main UI
st.title("Online Banking System  🏦 !")

if menu == "Creat a Account":
    st.header("Creat Your Online Account !")
account_holder_name = st.text_input(
        "Account Holder Name",  # Label
        placeholder="Enter your full name (e.g., John Doe)",  # Guides user input
        help="This should match the name on your bank account for verification.",  # Tooltip
        max_chars=50  # Optional: Limit input length
    )

pin = st.number_input("PIN" , step=1)

initial_amount = st.number_input(
        "Initial Amount",
        min_value=0.0

)
if st.button("Create Account"):
    new_account = Main(account_holder_name,pin,initial_amount)
    st.session_state.accounts.append(new_account)
    st.success(f"""
    ## Your Account Has Been Created Successfully!!
    ### Your Account Number is {new_account.account_number}
    """)

elif menu == "Show Account":
    st.header("Account Detials")

    for acc in st.session_state.accounts:
        st.write(acc.account_number, acc.account_holder,acc.ini_amount)

elif menu == "Get Account":
    acc_num = st.number_input(

        "Enter your Account Number",  
        placeholder="Enter a 4 digit Account Number",
    )
    if st.button('Track Account'):
        for get_acc in st.session_state.accounts:
            if get_acc.account_number == acc_num:
                st.success(f"""
                ### Account Holder : {get_acc.account_holder}
                ### Account Number : {get_acc.account_number}
                ### Account Ballance : {get_acc.ini_amount}

""")
elif menu == "Deposit Amount":
    st.header("Deposite your amount !")
    acc_num = st.number_input(
        "Enter Account Number",

    )
    deposit_amount = st.number_input(
        "Enter amount you want to deposit",
    )

    if st.button("deposit amount"):
        for dep_acc in st.session_state.accounts:
            if dep_acc.account_number == acc_num:
                dep_acc.deposit_amount(deposit_amount)
                st.success(f"## you deposit {deposit_amount} in your account")
                st.success(f"## you Current ballance is {dep_acc.ini_amount} in your account")


elif menu == "Withdraw Amount":
    st.header("Withdraw your amount!")

    acc_num = st.number_input("Enter Account Number", step=1)
    pin = st.number_input("Enter Pin", step=1)
    withdraw_amount = st.number_input("Enter amount to withdraw", min_value=1)

    if st.button("Withdraw"):
        for w_acc in st.session_state.accounts:
            if w_acc.account_number == acc_num and w_acc.pin == pin:

                result = w_acc.withdraw(withdraw_amount)
                
                st.success(
                    f"You withdrew {withdraw_amount} | "
                    f"your curren ballance is {w_acc.ini_amount}")
                break
        else:
            st.error("Invalid account number or PIN")
elif menu == "Delete Account":
    acc_num = st.number_input("Enter Account Number", step=1)
    pin = st.number_input("Enter Pin", step=1)

    if st.button("Delete Account"):
        # We find the account and remove it from the list
        account_to_remove = None
        
        for w_acc in st.session_state.accounts:
            if w_acc.account_number == acc_num and w_acc.pin == pin:
                account_to_remove = w_acc
                break
        
        if account_to_remove:
            st.session_state.accounts.remove(account_to_remove)
            st.success("Your account has been permanently removed!")
        else:
            st.error("Could not delete! Invalid account number or PIN.")