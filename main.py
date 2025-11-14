import tkinter
import tkinter.messagebox

import matplotlib as plt

from user import User

plt.use('TkAgg')

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)


# Method to read data from user.txt
def get_user_data():
    user_list = []
    file = open("user.txt", "r")
    for line in file:
        user_data = line.split(",")
        # When deleting user, we only change password to XXXX instead of actually deleting it
        # So we check user if they have the password of XXXX
        if user_data[1] != "XXXX":
            user_list.append(User(user_data[0], user_data[1], float(user_data[2])))
    file.close()
    return user_list


# Class that represents ATM Simulator
class ATMSimulatorGUI:
    def __init__(self):
        # Attributes used for the program
        # Login
        self.strvar_login_msg = None
        self.strvar_username = None
        self.strvar_pin = None
        self.ent_username = None
        self.ent_pin = None
        self.btn_login = None
        self.login_attempt = 0
        self.logged_in_user = None
        # User main
        self.fr_user_main = None
        self.strvar_transaction_amount = None
        self.strvar_account_balance = None
        self.ent_new_pin = None
        self.btn_update_pin = None
        self.str_var_new_pin = None
        # Admin main
        self.fr_admin_main = None
        self.strvar_new_user_username = None
        self.strvar_new_user_pin = None
        self.strvar_delete_user_username = None
        self.fr_add_user = None
        self.fr_delete_user = None
        self.fr_graph = None

        # Get users from file
        self.users = get_user_data()

        # Font styles
        self.font_title = ("Century Gothic", 25, "bold")
        self.font_emp = ("Century Gothic", 14, "bold")
        self.font_default = ("Century Gothic", 12)

        # Create main window
        self.main_window = tkinter.Tk()
        self.main_window.title("ATM Simulator")
        self.main_window.geometry("600x600")
        self.main_window.resizable(False, False)

        # Create login frame
        self.fr_login = self.create_login_frame()

        # Start mainloop
        tkinter.mainloop()

    # Method that create login frame
    def create_login_frame(self):
        # Create frame
        fr_login = tkinter.Frame(self.main_window)

        # Create grid for frame
        fr_login.columnconfigure(0, weight=1)
        fr_login.columnconfigure(1, weight=3)

        # Create title label
        lbl_title = tkinter.Label(
            fr_login,
            text="Login to your Account"
        )

        lbl_title.config(
            font=self.font_title
        )

        lbl_title.grid(
            column=0,
            row=0,
            columnspan=2,
            pady=20
        )

        # Create StringVar objects
        self.strvar_login_msg = tkinter.StringVar()
        self.strvar_username = tkinter.StringVar()
        self.strvar_pin = tkinter.StringVar()

        # Create label and entry (login form)
        lbl_login_msg = tkinter.Label(
            fr_login,
            font=self.font_default,
            textvariable=self.strvar_login_msg,
            wraplength=500
        )

        lbl_login_msg.grid(
            column=0,
            row=1,
            columnspan=2
        )

        lbl_username = tkinter.Label(
            fr_login,
            font=self.font_default,
            text="Username:"
        )

        lbl_username.grid(
            column=0,
            row=2,
            pady=5,
            sticky='w'
        )

        self.ent_username = tkinter.Entry(
            fr_login,
            font=self.font_default,
            width=25,
            textvariable=self.strvar_username
        )

        self.ent_username.grid(
            column=1,
            row=2,
            pady=5
        )

        lbl_pin = tkinter.Label(
            fr_login,
            font=self.font_default,
            text="PIN:"
        )

        lbl_pin.grid(
            column=0,
            row=3,
            pady=15,
            sticky='w'
        )

        self.ent_pin = tkinter.Entry(
            fr_login,
            font=self.font_default,
            width=25,
            textvariable=self.strvar_pin,
            show="*"
        )

        self.ent_pin.grid(
            column=1,
            row=3,
            pady=15
        )

        # Create frame
        fr_btn = tkinter.Frame(
            fr_login
        )
        fr_btn.grid(
            column=0,
            columnspan=2,
            row=4,
            padx=(50, 0)
        )
        fr_btn.columnconfigure(0, weight=1)
        fr_btn.columnconfigure(1, weight=1)

        # Create button
        self.btn_login = tkinter.Button(
            fr_btn,
            text="Login",
            command=self.login,
            font=self.font_default,
            width=10
        )

        self.btn_login.grid(
            column=0,
            row=0,
            padx=10,
            sticky="W"
        )

        btn_exit = tkinter.Button(
            fr_btn,
            text='Exit',
            command=self.main_window.destroy,
            font=self.font_default,
            width=10
        )

        btn_exit.grid(
            column=1,
            row=0,
            padx=10
        )

        # Pack main frame
        fr_login.pack()

        return fr_login

    # Method that creates user main frame
    def create_user_main_frame(self, logged_in_user):
        # Create user frame
        fr_user_main = tkinter.Frame(self.main_window)

        # Create grid for frame
        fr_user_main.columnconfigure(0, weight=1)
        fr_user_main.columnconfigure(1, weight=1)
        fr_user_main.columnconfigure(2, weight=1)

        # Header
        lbl_username = tkinter.Label(
            fr_user_main,
            text="Hello, " + logged_in_user.get_username() + "!",
            font=self.font_title
        )

        lbl_username.grid(
            column=0,
            row=0,
            columnspan=3
        )

        # Create frame
        fr_transaction = tkinter.Frame(
            fr_user_main,
            highlightbackground="lightgray",
            highlightthickness=1
        )

        fr_transaction.grid(
            row=1,
            column=0,
            columnspan=3,
            pady=20
        )

        # Create grid for frame
        fr_transaction.columnconfigure(0, weight=1)
        fr_transaction.columnconfigure(1, weight=2)

        # Create StringVar object
        self.strvar_transaction_amount = tkinter.StringVar()
        self.strvar_account_balance = tkinter.StringVar()

        # Set account balance
        self.strvar_account_balance.set("${:,.2f}".format(self.logged_in_user.get_account_balance()))

        # Label and Entry
        lbl_account_balance = tkinter.Label(
            fr_transaction,
            text="Account Balance: ",
            font=self.font_emp
        )

        lbl_account_balance.grid(
            row=0,
            column=0,
            columnspan=1,
            padx=20,
            pady=(20, 5)
        )

        lbl_account_balance_amount = tkinter.Label(
            fr_transaction,
            font=self.font_emp,
            textvariable=self.strvar_account_balance

        )

        lbl_account_balance_amount.grid(
            row=0,
            column=1,
            columnspan=1,
            padx=20,
            pady=(20, 5)
        )

        lbl_transaction_amount = tkinter.Label(
            fr_transaction,
            font=self.font_default,
            text="Amount:"
        )

        lbl_transaction_amount.grid(
            column=0,
            row=1,
            padx=20,
            pady=20
        )

        ent_transaction_amount = tkinter.Entry(
            fr_transaction,
            font=self.font_default,
            width=20,
            textvariable=self.strvar_transaction_amount
        )

        ent_transaction_amount.grid(
            column=1,
            row=1,
            padx=20,
            pady=20
        )

        # Create frame
        fr_btn1 = tkinter.Frame(
            fr_transaction
        )
        fr_btn1.grid(
            column=0,
            columnspan=2,
            row=2,
            padx=20,
            pady=20
        )

        # Create grid for frame
        fr_btn1.columnconfigure(0, weight=1)
        fr_btn1.columnconfigure(1, weight=1)

        # Create button
        btn_deposit = tkinter.Button(
            fr_btn1,
            text="Deposit",
            command=self.deposit,
            font=self.font_default,
            width=15
        )

        btn_deposit.grid(
            column=0,
            row=0,
            padx=10,
            sticky="W"
        )

        btn_withdraw = tkinter.Button(
            fr_btn1,
            text='Withdraw',
            command=self.withdraw,
            font=self.font_default,
            width=15
        )

        btn_withdraw.grid(
            column=1,
            row=0,
            padx=10
        )

        # Create frame
        fr_account_settings = tkinter.Frame(
            fr_user_main,
            highlightbackground="lightgray",
            highlightthickness=1
        )

        fr_account_settings.grid(
            row=2,
            column=0,
            columnspan=3,
            pady=20
        )

        # Create grid for frame
        fr_account_settings.columnconfigure(0, weight=1)
        fr_account_settings.columnconfigure(1, weight=3)

        lbl_account_settings = tkinter.Label(
            fr_account_settings,
            font=self.font_emp,
            text="Account Settings"
        )

        lbl_account_settings.grid(
            column=0,
            row=0,
            columnspan=2
        )

        # Create frame
        fr_btn2 = tkinter.Frame(
            fr_account_settings
        )

        fr_btn2.grid(
            column=0,
            row=1,
            columnspan=2,
            padx=20,
            pady=20
        )

        fr_btn2.columnconfigure(0, weight=1)
        fr_btn2.columnconfigure(1, weight=1)

        btn_change_pin = tkinter.Button(
            fr_btn2,
            font=self.font_default,
            text="Change PIN",
            width=15,
            command=self.activate_change_pin
        )

        btn_change_pin.grid(
            column=0,
            row=0,
            padx=10
        )

        btn_logout = tkinter.Button(
            fr_btn2,
            font=self.font_default,
            text="Logout",
            width=15,
            command=self.logout
        )

        btn_logout.grid(
            column=1,
            row=0,
            padx=10
        )

        # Create frame
        fr_change_pin = tkinter.Frame(
            fr_account_settings,
        )

        fr_change_pin.columnconfigure(0, weight=1)
        fr_change_pin.columnconfigure(1, weight=2)

        # Create change pin form
        lbl_change_pin = tkinter.Label(
            fr_change_pin,
            text="Change Pin:",
            font=self.font_default
        )

        lbl_change_pin.grid(
            column=0,
            row=0,
            padx=10
        )

        self.str_var_new_pin = tkinter.StringVar()

        self.ent_new_pin = tkinter.Entry(
            fr_change_pin,
            font=self.font_default,
            textvariable=self.str_var_new_pin,
            state='disabled',
            show="*"
        )

        self.ent_new_pin.grid(
            column=1,
            row=0,
            padx=10
        )

        fr_change_pin.grid(
            column=0,
            row=2,
            columnspan=2,
            padx=20,
            pady=20
        )

        self.btn_update_pin = tkinter.Button(
            fr_change_pin,
            font=self.font_default,
            text="Update PIN",
            width=15,
            state='disabled',
            command=self.update_pin
        )

        self.btn_update_pin.grid(
            column=2,
            row=0,
            padx=10
        )

        return fr_user_main

    def login(self):
        # Increase login attempt to count number of tries
        self.login_attempt += 1
        # Check if there are already 3 login attempts
        if self.login_attempt <= 3:
            if self.strvar_username.get() == "SysAdmin" and self.strvar_pin.get() == "1357":
                self.fr_login.forget()
                self.fr_admin_main = self.create_admin_main_frame()
                self.fr_admin_main.pack()
            # Check if user exists based on username
            elif self.user_exist(self.strvar_username.get()):
                temp_user = self.user_exist(self.strvar_username.get())
                # Check if pin matches
                if temp_user.get_pin() == self.strvar_pin.get() and temp_user.get_pin() != "XXXX":
                    self.logged_in_user = temp_user
                    self.fr_login.forget()
                    self.fr_user_main = self.create_user_main_frame(self.logged_in_user)
                    self.fr_user_main.pack()
                else:
                    self.strvar_login_msg.set("Invalid username/pin! Please try again.")
            else:
                self.strvar_login_msg.set("Invalid username/pin! Please try again.")
        else:  # User already exceeded 3 logins attempts, so we make the login form disabled
            self.strvar_login_msg.set("Number of login attempts exceeded. Please try again later.")
            self.btn_login['state'] = "disabled"
            self.ent_username['state'] = 'disabled'
            self.ent_pin['state'] = 'disabled'

    def withdraw(self):
        transaction_amount = self.strvar_transaction_amount.get()
        try:
            if float(transaction_amount) > 1000:
                tkinter.messagebox.showerror("Invalid Amount", "Withdrawal Amount should not be greater than 1000.")
            elif float(transaction_amount) < 1:
                raise ValueError
            elif float(transaction_amount) % 10 != 0:
                tkinter.messagebox.showerror("Invalid Amount", "Withdrawal Amount should be in multiples of $10.")
            else:
                self.logged_in_user.withdraw(float(transaction_amount))
                str_transaction_amount = "${:,.2f}".format(float(transaction_amount))
                self.strvar_account_balance.set("${:,.2f}".format(self.logged_in_user.get_account_balance()))
                tkinter.messagebox.showinfo("Withdraw Successful",
                                            "You have successfully withdrawn " + str_transaction_amount)
                self.update_users_file()
        except ValueError:
            tkinter.messagebox.showerror(
                "Invalid Amount",
                "Amount should be a number and should not be greater than $1000 and not less than $1. It should also "
                "be in multiples of $10. "
            )

    def deposit(self):
        transaction_amount = self.strvar_transaction_amount.get()
        try:
            if float(transaction_amount) < 1:
                raise ValueError
            else:
                self.logged_in_user.deposit(float(transaction_amount))
                str_transaction_amount = "${:,.2f}".format(float(transaction_amount))
                self.strvar_account_balance.set("${:,.2f}".format(self.logged_in_user.get_account_balance()))
                tkinter.messagebox.showinfo("Withdraw Successful",
                                            "You have successfully deposited " + str_transaction_amount)
                self.update_users_file()
        except ValueError:
            tkinter.messagebox.showerror(
                "Invalid Amount",
                "Amount should be a number and should not be less than $1."
            )

    # Method to update file
    def update_users_file(self):
        file = open("user.txt", "w")
        str_user_list = []
        for user in self.users:
            str_user = f"{user.get_username()},{user.get_pin()},{user.get_account_balance()}\n"
            str_user_list.append(str_user)
        file.writelines(str_user_list)
        file.close()

    # Activate change pin form
    def activate_change_pin(self):
        self.ent_new_pin['state'] = 'normal'
        self.btn_update_pin['state'] = 'normal'

    # Method to update pin
    def update_pin(self):
        try:
            new_pin = int(self.str_var_new_pin.get().strip())
            if len(str(new_pin)) < 4:
                raise ValueError
            else:
                self.logged_in_user.set_pin(str(new_pin))
                self.update_users_file()
                tkinter.messagebox.showinfo("Change PIN Successful", "You have successfully changed your PIN")

        except ValueError:
            tkinter.messagebox.showerror(
                "Invalid PIN",
                "PIN should be at least 4 digits."
            )

    def logout(self):
        if self.fr_user_main:
            self.fr_user_main.forget()
        if self.fr_admin_main:
            self.fr_admin_main.forget()
        self.logged_in_user = None
        self.login_attempt = 0
        self.fr_login.pack()

    # Method that checks if user exists
    def user_exist(self, username):
        for user in self.users:
            if user.get_username() == username:
                return user
        return None

    def create_admin_main_frame(self):
        self.main_window.geometry("650x900")
        # Create main admin frame
        fr_admin = tkinter.Frame(self.main_window)

        # Create grid for frame
        fr_admin.columnconfigure(0, weight=1)
        fr_admin.columnconfigure(1, weight=2)

        # Create admin label
        lbl_admin_name = tkinter.Label(
            fr_admin,
            text="Admin",
            font=self.font_title,
            justify="center"
        )

        lbl_admin_name.grid(
            column=0,
            columnspan=2,
            row=0
        )

        # Create Add User Frame
        self.fr_add_user = tkinter.Frame(
            fr_admin,
            highlightbackground="lightgray",
            highlightthickness=1
        )
        self.fr_add_user.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=20
        )

        self.fr_add_user.columnconfigure(0, weight=1)
        self.fr_add_user.columnconfigure(0, weight=3)

        # Create label
        lbl_add_new_user = tkinter.Label(
            self.fr_add_user,
            text="Add New User",
            font=self.font_emp
        )

        lbl_add_new_user.grid(
            row=0,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        # Create StringVar
        self.strvar_new_user_username = tkinter.StringVar()
        self.strvar_new_user_pin = tkinter.StringVar()

        # Create label and entry (add user form)
        lbl_username = tkinter.Label(
            self.fr_add_user,
            font=self.font_default,
            text="Username:"
        )

        lbl_username.grid(
            column=0,
            row=1,
            padx=20,
            pady=5
        )

        ent_username = tkinter.Entry(
            self.fr_add_user,
            font=self.font_default,
            width=25,
            textvariable=self.strvar_new_user_username
        )

        ent_username.grid(
            column=1,
            row=1,
            padx=20,
            pady=5
        )

        lbl_pin = tkinter.Label(
            self.fr_add_user,
            font=self.font_default,
            text="PIN:"
        )

        lbl_pin.grid(
            column=0,
            row=2,
            pady=5,
            padx=20
        )

        ent_pin = tkinter.Entry(
            self.fr_add_user,
            font=self.font_default,
            width=25,
            textvariable=self.strvar_new_user_pin,
            show="*"
        )

        ent_pin.grid(
            column=1,
            row=2,
            pady=15,
            padx=5
        )

        btn_add_user = tkinter.Button(
            self.fr_add_user,
            font=self.font_default,
            width=15,
            text="Add User",
            command=self.add_new_user
        )

        btn_add_user.grid(
            column=0,
            columnspan=2,
            row=3,
            pady=10
        )

        # Create Delete User Frame
        self.fr_delete_user = tkinter.Frame(
            fr_admin,
            highlightbackground="lightgray",
            highlightthickness=1
        )

        self.fr_add_user.columnconfigure(0, weight=1)
        self.fr_add_user.columnconfigure(0, weight=3)

        # Create label
        lbl_delete_user = tkinter.Label(
            self.fr_delete_user,
            text="Delete User",
            font=self.font_emp
        )

        lbl_delete_user.grid(
            row=0,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        # Create StringVar
        self.strvar_delete_user_username = tkinter.StringVar()

        # Label and entry
        lbl_delete_user_username = tkinter.Label(
            self.fr_delete_user,
            font=self.font_default,
            text="User to Delete:"
        )

        lbl_delete_user_username.grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        ent_delete_user_username = tkinter.Entry(
            self.fr_delete_user,
            font=self.font_default,
            textvariable=self.strvar_delete_user_username
        )

        ent_delete_user_username.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        self.fr_delete_user.grid(
            row=3,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        btn_delete_user = tkinter.Button(
            self.fr_delete_user,
            font=self.font_default,
            width=15,
            text="Delete User",
            command=self.delete_user
        )

        btn_delete_user.grid(
            column=0,
            columnspan=2,
            row=3,
            pady=10
        )

        # Plot user account balances
        btn_plot_account_balance = tkinter.Button(
            fr_admin,
            font=self.font_default,
            text="Plot Account Balances",
            width=25,
            command=self.plot_account_balances
        )

        btn_plot_account_balance.grid(
            row=4,
            column=0,
            columnspan=2
        )

        self.fr_graph = tkinter.Frame(
            fr_admin
        )

        self.fr_graph.grid(
            row=5,
            column=0,
            columnspan=2,
            pady=10
        )

        btn_logout = tkinter.Button(
            fr_admin,
            font=self.font_default,
            text="Logout",
            width=15,
            command=self.logout
        )

        btn_logout.grid(
            column=0,
            columnspan=2,
            row=6,
            padx=10
        )

        return fr_admin

    def add_new_user(self):
        try:
            username = self.strvar_new_user_username.get()
            pin = int(self.strvar_new_user_pin.get())
            if len(username.strip()) < 5:
                raise ValueError
            if len(str(pin)) < 4:
                raise ValueError
            else:
                new_user = User(username, pin, 0)
                self.users.append(new_user)
                self.update_users_file()
                tkinter.messagebox.showinfo("New User Successfully Added", f"{username} has been added!")
        except ValueError:
            tkinter.messagebox.showerror(
                "Invalid Username/PIN",
                "Username should be at least 5 characters and PIN should be at least a 4-digit number."
            )

    def delete_user(self):
        username = self.strvar_delete_user_username.get()
        try:
            user_to_delete = self.user_exist(username)
            if user_to_delete is None:
                raise ValueError
            else:
                user_to_delete.set_pin('XXXX')
                self.update_users_file()
                self.users = get_user_data()
                tkinter.messagebox.showinfo("User Deleted", f"{username} has been deleted!")

        except ValueError:
            tkinter.messagebox.showerror(
                "Delete Error",
                f"Something went wrong when deleting {username}"
            )

    def plot_account_balances(self):
        self.fr_graph.destroy()
        self.fr_graph = tkinter.Frame(
            self.fr_admin_main
        )

        self.fr_graph.grid(
            row=5,
            column=0,
            columnspan=2,
            pady=10
        )

        data = {}
        for user in self.users:
            data[user.get_username()] = user.get_account_balance()

        usernames = data.keys()
        balances = data.values()

        # Create bar graph
        figure = Figure(figsize=(5, 2.5), dpi=100)

        # Create FigureCanvas
        fig_canvas = FigureCanvasTkAgg(figure, self.fr_graph)

        # Create axes
        axes = figure.add_subplot()

        # Create bar
        axes.bar(usernames, balances)
        axes.set_title("Users and Their Account Balances")
        axes.set_ylabel("Account Balance")
        axes.set_xlabel("User")

        # Add to frame
        fig_canvas.get_tk_widget().pack(
            side="top", fill="both", expand=1
        )


# Main method
def main():
    gui = ATMSimulatorGUI()


# Call main function
main()
