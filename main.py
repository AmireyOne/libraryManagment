from customtkinter import *
from pl.form.login.login import App
from pl.form.User.main_page import App_main_User
from pl.form.Admin.main_page import App_main_Admin
from fontAndcolor.fontAndcolorAndimg import *
import sqlalchemy
import pyodbc
import CTkMenuBar
from tkinter import messagebox
import datetime
import CTkMenuBar
import PIL
import jdatetime
import customtkinter as cu



if __name__=="__main__":

    screen = CTk()
    screen.geometry("1700x900+90+70")
    screen.configure(fg_color=color_light_blue)
    screen.iconbitmap("book_icon_.ico")
    screen.title("مدیریت کتابخانه")
    screen.resizable(False, False)
    set_appearance_mode("light")


    App(screen)

    screen.mainloop()
