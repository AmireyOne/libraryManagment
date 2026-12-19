import customtkinter as cu
from customtkinter import *
import tkinter
from tkinter import ttk
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import Membership , Books , Book_loan
from datetime import datetime , timedelta

class Frame_book_loan():

    def frame_book_loan(self, screen):

        self.name = StringVar()
        self.family = StringVar()
        self.nationalcode = StringVar()
        self.phonenumber = StringVar()
        self.homenumber = StringVar()
        self.paymony = StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_book_loan = CTkFrame(self.main_frame)
        self.frame_book_loan.configure(
            width=600,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_book_loan.place(x=100, y=25)

        self.lblsearchbook = (CTkLabel(self.frame_book_loan, text=": درباره کتاب  ", fg_color=color_deep_blue, text_color="white", font=font_25, bg_color="transparent"))
        self.lblsearchbook.place_forget()

        self.entrysearchbook = CTkEntry(self.frame_book_loan, placeholder_text="... نام کتاب ، نام نویسنده و ",  width=200, height=40, font=font_20, justify=CENTER)

        self.entrysearchbook.place_forget()

        self.btnsearchbook = CTkButton(self.frame_book_loan, width=150, height=40, text="جست و جو",
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_search_btn,
                                   hover_color=color_search_btn_hover, font=font_25, command=self.search)

        self.btnsearchbook.place_forget()

        self.vaziat1_frame = (CTkFrame(self.frame_book_loan, width=500, height=200, fg_color=color_deep_blue))
        self.vaziat1_frame.place_forget()
        self.vaziat1 = CTkLabel(self.vaziat1_frame, font=font_40)
        self.vaziat1.place_forget()


        self.tbl_show_book = ttk.Treeview(
            self.frame_book_loan,
            columns=("c1", "c2", "c3","c4" ),
            height=20,
            show="headings"

        )
        self.tbl_show_book.place_forget()


        self.tbl_show_book.column("#1", width=100, anchor=S)
        self.tbl_show_book.column("#2", width=150, anchor=S)
        self.tbl_show_book.column("#3", width=200, anchor=S)
        self.tbl_show_book.column("#4", width=100, anchor=S)

        self.tbl_show_book.heading("#1", text="ژانر")
        self.tbl_show_book.heading("#2", text="نام نویسنده")
        self.tbl_show_book.heading("#3", text="نام کتاب")
        self.tbl_show_book.heading("#4", text="آیدی")
        self.tbl_show_book.bind("<ButtonRelease-1>", self.TakeAndInsertonFrame)

        self.scroolbar_table = ttk.Scrollbar(
            self.tbl_show_book,
            orient='vertical',
        )
        self.tbl_show_book.configure(yscrollcommand=self.scroolbar_table.set)
        self.scroolbar_table.place(relx=1, rely=0, relheight=1, anchor='ne')
        self.table_show_book()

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


        #right_frame


        self.frame_search_membership = CTkFrame(self.main_frame)
        self.frame_search_membership.configure(
            width=950,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_search_membership.place(x=720, y=25)



        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_search_membership, width=40, height=40, corner_radius=10, text="",
                                  image=self.my_image, fg_color=color_deep_blue, command=self.close_fram_member_renewal
                                  )
        self.btnclose.place(x=880, y=15)

        self.lblsearch = CTkLabel(self.frame_search_membership, text=": کد ملی  ", fg_color=color_deep_blue,
                                  text_color="white", font=font_25, bg_color="transparent").place(x=680, y=35)
        self.entrysearch = CTkEntry(self.frame_search_membership, placeholder_text=" کد ملی را وارد کنید ",
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrysearch.place(x=400, y=30)

        self.btnsearch = CTkButton(self.frame_search_membership, width=200, height=40, text="جست و جو",
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_search_btn,
                                   hover_color=color_search_btn_hover, font=font_25, command=self.search_nationalcode)
        self.btnsearch.place(x=150, y=30)



        # table
        self.tbl_show_member = ttk.Treeview(
            self.frame_search_membership,
            columns=("c1", "c2", "c3", "c4", "c5"),
            height=28,
            show="headings"

        )
        self.tbl_show_member.place(x=25, y=115)

        self.tbl_show_member.column("#1", width=200, anchor=S)
        self.tbl_show_member.column("#2", width=200, anchor=S)
        self.tbl_show_member.column("#3", width=200, anchor=S)
        self.tbl_show_member.column("#4", width=200, anchor=S)
        self.tbl_show_member.column("#5", width=100, anchor=S)
        self.tbl_show_member.heading("#1", text="تلفن همراه")
        self.tbl_show_member.heading("#2", text="کد ملی")
        self.tbl_show_member.heading("#3", text="نام خانوادگی")
        self.tbl_show_member.heading("#4", text="نام ")
        self.tbl_show_member.heading("#5", text="آیدی")
        self.tbl_show_member.bind("<ButtonRelease-1>", self.Takevaluetabale)

        self.scroolbar_table = ttk.Scrollbar(
            self.tbl_show_member,
            orient='vertical',
        )
        self.tbl_show_member.configure(yscrollcommand=self.scroolbar_table.set)
        self.scroolbar_table.place(relx=1, rely=0, relheight=1, anchor='ne')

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
        self.table_show_member()


        #defs

    def close_fram_member_renewal(self):
        self.frame_book_loan.place_forget()
        self.main_frame.place_forget()

    def cleantable(self):
        for item in self.tbl_show_member.get_children():
            self.tbl_show_member.delete((item))

    def cleantablebook(self):
        for item in self.tbl_show_book.get_children():
            self.tbl_show_book.delete((item))

    def table_show_member(self):
        rep = Repository()
        resualt = rep.Read(Membership)
        if len(resualt) > 0:
            for item in resualt:
                self.tbl_show_member.insert('', "end", text="1",
                                            values=[item.phonenumber, item.nationalcode, item.family, item.name,
                                                    item.id])

    def Takevaluetabale(self, event):
        self.vaziat1_frame.place_forget()

        self.select_row = self.tbl_show_member.selection()
        if self.select_row:
            self.tbl_show_book.place(x=25, y=315)
            self.lblsearchbook.place(x=440, y=235)
            self.entrysearchbook.place(x=210, y=230)
            self.btnsearchbook.place(x=40, y=230)
            self.vaziat1.place(x=160,y=90)

            self.select_item = self.tbl_show_member.item(self.select_row)["values"]
            self.id = self.select_item[4]
            self.name_member = self.select_item[3]
            self.family_member = self.select_item[2]
            rep = Repository()
            resualt = rep.ReadById(Membership, self.id)
            time = datetime.now() - timedelta(days=365)

            if resualt.time_membership >= time:
                self.vaziat1_frame.place(x=50, y=10)
                self.vaziat1.place(x=160, y=90)
                self.vaziat1.configure(text="دارای عضویت" , text_color="#146d05")

            else:
                self.vaziat1_frame.place(x=50, y=10)
                self.vaziat1.place(x=110, y=90)
                self.vaziat1.configure(text="نیاز به تمدید عضویت" , text_color="red")
                self.tbl_show_book.place_forget()
                self.lblsearch.place_forget()
                self.entrysearch.place_forget()
                self.btnsearch.place_forget()



    def search_nationalcode(self):
        value = self.entrysearch.get()
        rep = Repository()
        resualt = rep.Search_member_national(Membership, value)
        if resualt == False:
            messagebox.showerror("خطا", "لطفا فقط کد ملی را وارد کنید")
        else:
            self.cleantable()
            for item in resualt:
                self.tbl_show_member.insert('', "end", text="1",
                                            values=[item.phonenumber, item.nationalcode, item.family, item.name,
                                                    item.id])

    def table_show_book(self):
        rep = Repository()
        resualt = rep.Read(Books)
        if len(resualt) > 0:
            for item in resualt:
                self.tbl_show_book.insert('', "end", text="1", values=[ item.janr_Book,item.writer_Book, item.name_Book, item.id])


    def TakeAndInsertonFrame(self, event):

        self.select_row = self.tbl_show_book.selection()
        if self.select_row:
            self.select_item = self.tbl_show_book.item(self.select_row)["values"]
            self.id = self.select_item[3]
            self.name_book = self.select_item[2]
            rep = Repository()

            resualt=messagebox.askyesno("امانت کتاب" , "آیا کتاب مورد نظر به شخص مورد نظر ، به مدت یک هفته ، امانت داده شود؟")
            if resualt==True:
                time_now=datetime.now()
                time_next_week=datetime.now() + timedelta(days=7)
                membername=f"{self.name_member}  {self.family_member}"
                obj=Book_loan(self.name_book , membername , time_now , time_next_week)
                resualt1=rep.Add(obj)
                if resualt1 == True:
                    messagebox.showinfo("تایید" , "امانت با موفقیت ثبت شد" )


                else:
                    messagebox.showerror("خطا" , "مشکلی در ثبت امانت پیش امد")







    def search(self):
        value = self.entrysearchbook.get()
        rep = Repository()
        resualt = rep.Search(Books, value)
        self.cleantablebook()
        for item in resualt:
            self.tbl_show_book.insert('', "end", text="1", values=[ item.janr_Book,item.writer_Book, item.name_Book, item.id])




