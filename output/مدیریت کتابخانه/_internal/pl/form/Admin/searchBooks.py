import customtkinter as cu
from customtkinter import *
import tkinter
from tkinter import ttk
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import Books


class Search_book():
    def search_book(self, screen):
        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.fram_all_books_and_search = CTkFrame(self.main_frame)
        self.fram_all_books_and_search.configure(
            width=750,
            height=850,
            fg_color=color_deep_blue

        )
        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.my_image_small = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(25, 25))
        self.btnclose = CTkButton(self.fram_all_books_and_search, width=40, height=40, corner_radius=10,
                                  image=self.my_image, text="", fg_color=color_deep_blue
                                  , command=self.close_fram_add_book)
        self.btnclose.place(x=685, y=15)
        self.fram_all_books_and_search.place(x=500, y=25)

        # table
        self.tbl_show_book = ttk.Treeview(
            self.fram_all_books_and_search,
            columns=("c1", "c2", "c3", "c4", "c5"),
            height=28,
            show="headings"

        )
        self.tbl_show_book.place(x=13, y=115)

        self.tbl_show_book.column("#1", width=140, anchor=S)
        self.tbl_show_book.column("#2", width=100, anchor=S)
        self.tbl_show_book.column("#3", width=180, anchor=S)
        self.tbl_show_book.column("#4", width=200, anchor=S)
        self.tbl_show_book.column("#5", width=100, anchor=S)
        self.tbl_show_book.heading("#1", text="تاریخ انتشار")
        self.tbl_show_book.heading("#2", text="ژانر")
        self.tbl_show_book.heading("#3", text="نام نوبسنده")
        self.tbl_show_book.heading("#4", text="نام کتاب")
        self.tbl_show_book.heading("#5", text="آیدی")
        self.tbl_show_book.bind("<ButtonRelease-1>", self.show_place_book)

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
            background="#002fe3",
            foreground="white",
            rowheight=25,
            fieldbackground="#5e7be9",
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

        # search

        self.lblsearch = CTkLabel(self.fram_all_books_and_search, text=": درباره کتاب  ", fg_color=color_deep_blue,
                                  text_color="white", font=font_25, bg_color="transparent").place(x=555, y=55)
        self.entrysearch = CTkEntry(self.fram_all_books_and_search, placeholder_text="... نام کتاب ، نام نویسنده و ",
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrysearch.place(x=290, y=50)

        self.btnsearch = CTkButton(self.fram_all_books_and_search, width=200, height=40, text="جست و جو",
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_search_btn,
                                   hover_color=color_search_btn_hover, font=font_25, command=self.search)
        self.btnsearch.place(x=40, y=50)

    #def

    def close_fram_add_book(self):
        self.fram_all_books_and_search.place_forget()
        self.main_frame.place_forget()

    def close_fram_place_book(self):
        self.frm.place_forget()


    def TakeAndInsertonFrame(self , event):
      pass

    def table_show_book(self):
        rep = Repository()
        resualt = rep.Read(Books)
        if len(resualt) > 0:
            for item in resualt:
                self.tbl_show_book.insert('', "end", text="1",
                                          values=[item.date_Book, item.janr_Book, item.writer_Book, item.name_Book,
                                                  item.id])

    def cleantable(self):
        for item in self.tbl_show_book.get_children():
            self.tbl_show_book.delete((item))

    def search(self):
        value = self.entrysearch.get()
        rep = Repository()
        resualt = rep.Search(Books, value)
        self.cleantable()
        for item in resualt:
            self.tbl_show_book.insert('', "end", text="1",
                                      values=[item.date_Book, item.janr_Book, item.writer_Book, item.name_Book,
                                              item.id])

    def show_place_book(self , event):
        self.select_row = self.tbl_show_book.selection()
        if self.select_row:
            self.select_item = self.tbl_show_book.item(self.select_row)["values"]
            self.id = self.select_item[4]
            rep=Repository()
            resualt=rep.ReadById(Books , self.id)
            self.frm = CTkFrame(self.fram_all_books_and_search ,
                           width=400,
                           height=250,
                           fg_color=color_deep_blue,
                           )
            self.frm.place(x=300 , y=140)
            lbllace=CTkLabel(self.frm , text="محل قرارگیری" , text_color="white" , font=font_25).place(x=150 , y=30)
            lblplace_book=CTkLabel(self.frm , text=f"نام سالن : {resualt.salon_book}" , text_color="white" , font=font_20).place(x=140 , y=100)
            lblplace_gafase=CTkLabel(self.frm , text=f"شماره قفسه : {resualt.ghafase_book}" , text_color="white" , font=font_20).place(x=160 , y=150)
            lblplace_row=CTkLabel(self.frm , text=f"شماره ردیف : {resualt.row_book}" , text_color="white" , font=font_20).place(x=160, y=200)

            self.btnclose = CTkButton(self.frm, width=20, height=20, corner_radius=10,
                                      image=self.my_image_small, text="", fg_color=color_deep_blue
                                      , command=self.close_fram_place_book)
            self.btnclose.place(x=340, y=20)

