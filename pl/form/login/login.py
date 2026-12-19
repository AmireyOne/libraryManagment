from customtkinter import *
from features.features import createPassword
from bl.blUsers import blUser
from be.classes import User
from features.store import user
from tkinter import messagebox
from fontAndcolor.fontAndcolorAndimg import *
from pl.form.User.main_page import App_main_User
from pl.form.Admin.main_page import App_main_Admin
import sqlalchemy
import pyodbc
import CTkMenuBar




blUsers = blUser()

class App(CTkFrame):
    def __init__(self, root):
        super().__init__(root)
        self.master = root
        self.createWidgets()




    def login(self):
        password = createPassword(self.password.get())
        auth_user = blUsers.loginUser(User, self.username.get(), password)
        if auth_user == False:
            messagebox.showerror( "خطا", "دوبار اقدام کنید")
        elif auth_user.role == 1:
            self.loginFrame.place_forget()
            user["name"] = auth_user.name
            App_main_Admin(self.master)

        elif auth_user.role == 3:
            self.loginFrame.place_forget()
            user["name"] = auth_user.name
            App_main_User(self.master)

    def createAdmin(self):
        password = createPassword(self.passwordField.get())
        obj = User(
            self.nameField.get(),
            self.familyField.get(),
            self.usernameField.get(),
            password,
            1,
        )
        add_admin = blUsers.Create(obj)
        if add_admin:
            self.loginFrame.place_forget()
            App_main_Admin(self.master)

    def createWidgets(self):
        users = blUsers.checkAdminExists(User)


        self.loginFrame = CTkFrame(
            self.master, width=600, height=650 , fg_color=color_deep_blue, corner_radius=20
        )
        self.loginFrame.place(x=530 , y=100)
        if users == False:
            self.lblmanagment=CTkLabel(
                self.loginFrame,
                text="~ ثبت نام مدیریت ~",
                font=font_25,
                text_color="white"

            ).place(x=215 , y=20)
            self.nameField = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_25,
                justify=CENTER,
                placeholder_text="نام",
                placeholder_text_color="#606060",
            )
            self.nameField.place(x=175, y=100)

            self.familyField = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="نام خانوادگی",
                placeholder_text_color="#606060",
            )
            self.familyField.place(x=175, y=200)

            self.usernameField = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="نام کاربری",
                placeholder_text_color="#606060",
            )
            self.usernameField.place(x=175, y=300)

            self.passwordField = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="رمز عبور",
                placeholder_text_color="#606060",
            )
            self.passwordField.place(x=175, y=400)

            self.passwordFieldrepeat = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="تکرار رمز عبور",
                placeholder_text_color="#606060",
            )
            self.passwordFieldrepeat.place(x=175, y=500)

            self.Button = CTkButton(
                self.loginFrame,
                text="ثبت نام",
                font=font_25,
                width=120,
                height=40,
                fg_color="#00aaff",
                command=self.createAdmin,
            )
            self.Button.place(x=240, y=570)
        else:
            self.lbllogin = CTkLabel(
                self.loginFrame,
                text="~ لطفا وارد شوید ~",
                font=font_25,
                text_color="white"

            ).place(x=215, y=150)
            self.username = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="نام کاربری",
                placeholder_text_color="#606060",
            )
            self.username.place(x=175, y=250)
            self.password = CTkEntry(
                self.loginFrame,
                width=250,
                corner_radius=5,
                border_width=0,
                font=font_20,
                justify=CENTER,
                placeholder_text="رمز عبور",
                placeholder_text_color="#606060",
            )
            self.password.place(x=175, y=330)
            self.Button = CTkButton(
                self.loginFrame,
                text="ورود",
                font=font_25,
                width=120,
                height=40,
                fg_color="#00aaff",
                command=self.login,
            )
            self.Button.place(x=240, y=420)