from customtkinter import *
import customtkinter as cu
from tkinter import ttk
from CTkMenuBar import *
from fontAndcolor.fontAndcolorAndimg import *
from datetime import datetime , timedelta
import jdatetime as jdate
from PIL import Image
from be.classes import Books , Book_loan , Membership
from dal.Repository import *
from tkinter import messagebox
from pl.form.Admin.fram_add_book import Frame_add_book
from pl.form.Admin.fram_up_and_delete_book import Fram_up_and_delete_book
from pl.form.Admin.searchBooks import Search_book
from pl.form.Admin.frame_add_membership import Frame_add_Membership
from pl.form.Admin.frame_up_member import  Frame_up_Membership
from pl.form.Admin.membership_renewal import Frame_Membership_renewal
from pl.form.Admin.book_loan import Frame_book_loan
import time
import threading
from pl.form.Admin.frame_add_user import Frame_add_user
from pl.form.Admin.searchAndUpUsers import Frame_up_users
from pl.form.Admin.upAnddeleteUser import Frame_up_user
import sqlalchemy
import pyodbc
import CTkMenuBar



class App_main_Admin(CTkFrame):
    def __init__(self, screen):
        super().__init__(screen)
        self.screen = screen
        self.createWidgets()

    def createWidgets(self):



        # Menu


        self.button_aaza=CTkButton(self.screen , text="مدیریت عضویت" , corner_radius=20 , fg_color=color_deep_blue , height= 50 , width=150 , font=font_25)
        self.button_aaza.place(x=1320, y=10)
        self.drop=CustomDropdownMenu(widget=self.button_aaza)
        self.drop.add_option(option= "افزودن عضویت جدید"  , command=self.show_frame_add_membership)
        self.drop.add_option(option="جست و جو ، حذف و ویرایش اعضا" , command=self.show_frame_up_membership)
        self.drop.add_separator()
        self.drop.add_option(option="تمدید عضویت" , command=self.show_frame_membership_renewal)
        self.drop.add_separator()
        self.drop.add_option(option="امانت کتاب" , command=self.show_frame_book_loan )
        self.drop.configure(font=font_20 , width=170 , hover_color="#6f89f0" , separator_color=color_deep_blue)


        self.button_book = CTkButton(self.screen, text="مدیریت کتاب ها", corner_radius=20, fg_color="#051554", height=50,width=150, font=font_25)
        self.button_book.place(x=1505 , y=10)

        self.drop = CustomDropdownMenu(widget=self.button_book)
        self.drop.add_option(option="ثبت کتاب جدید" , command=self.show_fram_add_book)
        self.drop.add_option(option= "حذف و ویرایش کتاب ها" , command=self.show_fram_up_and_delete_book)
        self.drop.add_option(option= "جست و جو کتاب ها" , command=self.show_fram_search_book)
        self.drop.configure(font=font_20 , width=180, hover_color="#6f89f0", separator_color=color_deep_blue)

        self.button_user = CTkButton(self.screen, text="مدیریت کاربران", corner_radius=20, fg_color="#051554", height=50,width=150, font=font_25)

        self.button_user.place(x=1140, y=10)
        self.drop = CustomDropdownMenu(widget=self.button_user, )
        self.drop.add_option(option="افزودن کاربر", command=self.show_frame_add_user )
        self.drop.add_option(option="جست و جو ، حذف و ویرایش کاربر", command=self.show_frame_up_users )
        self.drop.add_option(option=" حذف و ویرایش اطلاعات ورود", command=self.show_frame_up_user )
        self.drop.configure(font=font_20, width=150, hover_color="#6f89f0", separator_color=color_deep_blue)

        # mainframe
        self.reloadimg=CTkImage(light_image=Image.open("img/reload.png"), size=(30, 30))
        self.reloadbtn=CTkButton(self.screen , width=30 , height=30 , fg_color=color_deep_blue , text="" , image=self.reloadimg , command=self.reload)
        self.reloadbtn.place(x=1600 , y=125)

        self.book_loan = CTkFrame(
            self.screen,
            width=800,
            height=700,
            corner_radius=5,
            border_width=0,
            bg_color="#91a8ff",
            fg_color="#051554",
        )

        self.book_loan.place(x=850 , y=170)

        self.lblloan=CTkLabel(self.screen , text="~ امانات ~" , font=font_40 , text_color=color_deep_blue).place(x=1210 , y=100)
        #table

        self.tbl_show_book_loan = ttk.Treeview(
            self.book_loan,
            columns=("c1", "c2", "c3", "c4" , "c5"),
            height=20,
            show="headings"

        )
        self.tbl_show_book_loan.place(x= 25 , y=20)

        self.tbl_show_book_loan.column("#1", width=150, anchor=S)
        self.tbl_show_book_loan.column("#2", width=150, anchor=S)
        self.tbl_show_book_loan.column("#3", width=200, anchor=S)
        self.tbl_show_book_loan.column("#4", width=150, anchor=S)
        self.tbl_show_book_loan.column("#5", width=100, anchor=S)

        self.tbl_show_book_loan.heading("#1", text="تاریخ برگرداندن امانت")
        self.tbl_show_book_loan.heading("#2", text="تاریخ دریافت امانت")
        self.tbl_show_book_loan.heading("#3", text="شخص امانت برده")
        self.tbl_show_book_loan.heading("#4", text="نام کتاب")
        self.tbl_show_book_loan.heading("#5", text="آیدی")
        self.tbl_show_book_loan.bind("<ButtonRelease-1>", self.getseletion)

        self.scroolbar_table = ttk.Scrollbar(
            self.tbl_show_book_loan,
            orient='vertical',
        )
        self.tbl_show_book_loan.configure(yscrollcommand=self.scroolbar_table.set)
        self.scroolbar_table.place(relx=1, rely=0, relheight=1, anchor='ne')
        self.table_show_book_loan()

        self.style = ttk.Style()
        self.style.theme_use("default")
        self.style.configure(
            "Treeview",
            background="#92a6f0",
            foreground=color_deep_blue,
            rowheight=25,
            fieldbackground=color_light_blue,
            bordercolor="#343638",
            borderwidth=0
        )
        self.style.map('Treeview', background=[('selected', '#22559b')])

        self.style.configure("Treeview.Heading",
                             background="#4d5989",
                             foreground="white",
                             relief="flat")
        self.style.map("Treeview.Heading",
                       background=[('active', '#3484F0')])

        self.bookrenewal=CTkButton(self.book_loan , width=200 , height=80 , text="تمدید امانت" , fg_color="#ff229e" , corner_radius=15 , font=font_25 , state=DISABLED , command=self.bookrenewal1 )
        self.bookrenewal.place(x=420 , y=580)
        self.bookback=CTkButton(self.book_loan , width=200 , height=80 , text="بازگردانی امانت" , fg_color="#965af8" , corner_radius=15 , font=font_25 , state=DISABLED , command=self.bookback )
        self.bookback.place(x=180 , y=580)
        self.books = cu.CTkImage(light_image=Image.open("img/books.png"), size=(600, 800))
        self.lblimagebook=CTkLabel(self.screen , image=self.books  ,width=600 , height=800 , text="" ).place(x=120 , y=200)

        self.framedate = CTkFrame(self.screen, width=600, height=200, fg_color="#b9c5f3")
        self.framedate.place(x=0, y=0)

        self.lblhour = CTkLabel(self.framedate, text_color=color_deep_blue, font=font_40, text="ساعت").place(x=500, y=70)
        self.background_theard = threading.Thread(target=self.background_task)
        self.background_theard.daemon = True
        self.background_theard.start()

        self.lbldate=CTkLabel(self.framedate , text_color=color_deep_blue , font=font_40 , text="تاریخ امروز").place(x=150 , y=70)
        self.lbldate=CTkLabel(self.framedate , text_color=color_deep_blue , font=font_40 , text=f"{self.date.year} / {self.date.month} / {self.date.day}").place(x=130 , y=135)




    def reload(self):
        self.cleantable()
        self.table_show_book_loan()

    def cleantable(self):
        for item in self.tbl_show_book_loan.get_children():
            self.tbl_show_book_loan.delete((item))

    def getjalali(self, year, month, day):
        time = jdate.GregorianToJalali(year, month, day)
        return datetime(time.jyear, time.jmonth, time.jday)

    def table_show_book_loan(self):
        rep = Repository()
        resualt = rep.Read(Book_loan)
        if len(resualt) > 0:
            for item in resualt:
                date=self.getjalali(item.get_date.year , item.get_date.month , item.get_date.day)
                returne_date=self.getjalali(item.return_date.year , item.return_date.month , item.return_date.day)
                get=f"{date.year} /  {date.month} / {date.day}"
                return_date =f"{returne_date.year} /  {returne_date.month} / {returne_date.day}"
                self.tbl_show_book_loan.insert('', "end", text="1",values=[return_date , get, item.Member_name, item.Book_name, item.id])

    def getseletion(self , event):
        self.select_row = self.tbl_show_book_loan.selection()
        if self.select_row:
            self.select_item = self.tbl_show_book_loan.item(self.select_row)["values"]
            self.id = self.select_item[4]
            self.bookrenewal.configure(state=NORMAL)
            self.bookback.configure(state=NORMAL)

    def bookrenewal1(self):
            rep = Repository()

            book_name=""
            member_name=""
            date=datetime.now()
            return_date=datetime.now() + timedelta(days=5)
            print(date)
            print(return_date)

            objold=rep.ReadById(Book_loan , self.id)
            objnew=Book_loan( book_name , member_name , date , return_date)

            resualt=rep.renewal_book(objold , objnew)
            if resualt == True:
                messagebox.showinfo("تایید" , "تمدید امانت با موفقیت انجام شد")
                self.cleantable()
                self.table_show_book_loan()
                self.bookrenewal.configure(state=DISABLED)
                self.bookback.configure(state=DISABLED)
            else:
                messagebox.showerror("خطا" , "تمدید امانت با خطا مواجه شد")

    def bookback(self):
        resualt=messagebox.askyesno("بازگردانی کتاب" , "ایا این کتاب به کتابخانه برگردانده شود؟")
        if resualt==True:
            rep = Repository()
            resualt1=rep.DeleteById_Book_loan(Book_loan , self.id)
            if resualt1==True:
                messagebox.showinfo("تایید" , "این کتاب از لیست امانات حذف و به کتابخانه برگردانده شد")
                self.cleantable()
                self.table_show_book_loan()
            else:
                messagebox.showerror("خطا" , "خطایی در بازگردانی کتاب پیش امد")
    def show_fram_add_book(self):
        frm=Frame_add_book()
        frm.Fram_add_book( self.screen)

    def show_fram_up_and_delete_book(self):
        frm = Fram_up_and_delete_book()
        frm.fram_up_and_delete_book(self.screen)


    def show_fram_search_book(self):
        frm=Search_book()
        frm.search_book(self.screen)

    def show_frame_add_membership(self):
        frm=Frame_add_Membership()
        frm.frame_Add_Membership(self.screen)

    def show_frame_up_membership(self):
        frm=Frame_up_Membership()
        frm.frame_up_Membership(self.screen)

    def show_frame_membership_renewal(self):
        frm=Frame_Membership_renewal()
        frm.frame_Membership_renewal(self.screen)

    def show_frame_book_loan(self):
        frm=Frame_book_loan()
        frm.frame_book_loan(self.screen)

    def show_frame_add_user(self):
        frm = Frame_add_user()
        frm.frame_Add_user(self.screen)

    def show_frame_up_users(self):
        frm = Frame_up_users()
        frm.frame_up_users(self.screen)

    def show_frame_up_user(self):
        frm=Frame_up_user()
        frm.frame_up_user(self.screen)

    def background_task(self):

        while True:
            self.date=jdate.datetime.now()
            self.lblhour = CTkLabel(self.framedate, text_color=color_deep_blue, font=font_40, text=f"{self.date.hour}:{self.date.strftime('%M')}")
            self.lblhour.place(x=492, y=135)



            time.sleep(60)


