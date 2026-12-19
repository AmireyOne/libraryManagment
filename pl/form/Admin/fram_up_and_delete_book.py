import customtkinter as cu
from customtkinter import *
import tkinter
from tkinter import ttk
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import Books


class Fram_up_and_delete_book():

    def fram_up_and_delete_book(self, screen):

        self.BookTitle = StringVar()
        self.janr = StringVar()
        self.writer = StringVar()
        self.publisher = StringVar()
        self.date = StringVar()
        self.shabak = StringVar()
        self.placename = StringVar()
        self.Ghafasenumber = StringVar()
        self.rownumber = StringVar()

        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)
            # left_frame_up_delet
        self.fram_up_and_delete_book = CTkFrame(self.main_frame)
        self.fram_up_and_delete_book.configure(
            width=900,
            height=850,
            fg_color=color_deep_blue

        )
        self.fram_up_and_delete_book.place(x=10, y=25)



        self.lblbook = CTkLabel(self.fram_up_and_delete_book, text="اطلاعات کتاب", font=font_25,text_color="white").place(x=400,y=20)



        self.lblBookTitle = CTkLabel(self.fram_up_and_delete_book, text=": نام کتاب ", font=font_25,text_color="white").place( x=780, y=80)
        self.entryBookTitle = CTkEntry(self.fram_up_and_delete_book, textvariable=self.BookTitle, width=220, font=font_20)
        self.entryBookTitle.configure(justify='center', )
        self.entryBookTitle.place(x=505, y=80)

        self.lbljanr = CTkLabel(self.fram_up_and_delete_book, text=": ژانر ", font=font_25, text_color="white").place(x=350,y=80)
        self.entryjanr = CTkEntry(self.fram_up_and_delete_book, width=220,font=font_20, textvariable=self.janr)
        self.entryjanr.configure(justify='center', )
        self.entryjanr.place(x=70, y=80)

        self.lblwriter = CTkLabel(self.fram_up_and_delete_book, text=": نام نویسنده ", font=font_25,  text_color="white").place( x=780, y=150)
        self.entrywriter = CTkEntry(self.fram_up_and_delete_book, width=220, font=font_20, textvariable=self.writer)
        self.entrywriter.configure(justify='center', )
        self.entrywriter.place(x=505, y=150)

        self.lblpublisher = CTkLabel(self.fram_up_and_delete_book, text=": ناشر ", font=font_25,  text_color="white").place(x=350,   y=150)
        self.entrypublisher = CTkEntry(self.fram_up_and_delete_book, width=220,font=font_20, textvariable=self.publisher)
        self.entrypublisher.configure(justify='center', )
        self.entrypublisher.place(x=70, y=150)

        self.lbldate = CTkLabel(self.fram_up_and_delete_book, text=": تاریخ انتشار ", font=font_25, text_color="white").place( x=780, y=220)
        self.entrydate = CTkEntry(self.fram_up_and_delete_book, width=220, font=font_20,  justify='center',    textvariable=self.date)
        self.entrydate.place(x=505, y=220)


        self.lblshabak = CTkLabel(self.fram_up_and_delete_book, text=": شماره شابک ", font=font_25, text_color="white").place( x=350, y=220)



        self.entryshabak = CTkEntry(self.fram_up_and_delete_book,width=220,font=font_20, textvariable=self.shabak)
        self.entryshabak.configure(justify='center', )
        self.entryshabak.place(x=70, y=220)

        self.lblplace = CTkLabel(self.fram_up_and_delete_book, text="محل قرارگیری", font=font_25,text_color="white").place(  x=400,  y=320)

        self.lblplacename = CTkLabel(self.fram_up_and_delete_book, text=": نام سالن  ", font=font_25,  text_color="white").place(  x=500, y=400)
        self.entryplacename = CTkEntry(self.fram_up_and_delete_book,  width=220, font=font_20, textvariable=self.placename)
        self.entryplacename.configure(justify='center', )
        self.entryplacename.place(x=250, y=400)

        self.lblGhafasenumber = CTkLabel(self.fram_up_and_delete_book, text=": شماره قفسه ", font=font_25, text_color="white").place( x=500, y=480)
        self.entryGhafasenumber = CTkEntry(self.fram_up_and_delete_book,  width=220, font=font_20, textvariable=self.Ghafasenumber)
        self.entryGhafasenumber.configure(justify='center', )
        self.entryGhafasenumber.place(x=250, y=480)

        self.lblrownumber = CTkLabel(self.fram_up_and_delete_book, text=": شماره ردیف ", font=font_25,text_color="white").place( x=500, y=560)
        self.entryrownumber = CTkEntry(self.fram_up_and_delete_book,    width=220,  font=font_20, textvariable=self.rownumber)
        self.entryrownumber.configure(justify='center', )
        self.entryrownumber.place(x=250, y=560)

        self.btnrecord = CTkButton(
            self.fram_up_and_delete_book, width=250, height=90,
            text=" ویرایش کتاب ",  corner_radius=20, font=font_25,
            fg_color=color_up_btn, text_color="black",
            hover_color=color_up_btn_hover , command=self.up_books)

        self.btnrecord.place(x=480, y=680)

        self.btnclear = CTkButton(
            self.fram_up_and_delete_book, width=250, height=90,
            text=" حذف کتاب ", corner_radius=20, font=font_25, fg_color=color_delete_btn,
            text_color="black", hover_color=color_delete_btn_hover,
            command=self.delete_book)
        self.btnclear.place(x=210, y=680)



            #right_frame_search

        self.fram_all_books_and_search = CTkFrame(self.main_frame)
        self.fram_all_books_and_search.configure(
            width=750,
            height=850,
            fg_color=color_deep_blue

        )
        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.fram_all_books_and_search, width=40, height=40, corner_radius=10,
                                  image=self.my_image, text="", fg_color=color_deep_blue
                                  , command=self.close_fram_add_book)
        self.btnclose.place(x=685, y=15)
        self.fram_all_books_and_search.place(x=930, y=25)


        #table
        self.tbl_show_book = ttk.Treeview(
            self.fram_all_books_and_search,
            columns=("c1" , "c2" , "c3" , "c4" , "c5"),
            height=28,
            show="headings"

        )
        self.tbl_show_book.place(x=13 , y=115)

        self.tbl_show_book.column("#1" , width=140 , anchor=S)
        self.tbl_show_book.column("#2" , width=100 , anchor=S)
        self.tbl_show_book.column("#3" , width=180 , anchor=S)
        self.tbl_show_book.column("#4" , width=200 , anchor=S)
        self.tbl_show_book.column("#5" , width=100 , anchor=S)
        self.tbl_show_book.heading("#1" , text="تاریخ انتشار")
        self.tbl_show_book.heading("#2" , text="ژانر")
        self.tbl_show_book.heading("#3" , text="نام نوبسنده")
        self.tbl_show_book.heading("#4" , text="نام کتاب")
        self.tbl_show_book.heading("#5" , text="آیدی")
        self.tbl_show_book.bind("<ButtonRelease-1>", self.TakeAndInsertonFrame)

        self.scroolbar_table=ttk.Scrollbar(
            self.tbl_show_book,
            orient='vertical',
        )
        self.tbl_show_book.configure(yscrollcommand=self.scroolbar_table.set)
        self.scroolbar_table.place(relx=1 , rely=0 , relheight=1 , anchor='ne')
        self.table_show_book()

        self.style=ttk.Style()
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

    #search


        self.lblsearch=CTkLabel(self.fram_all_books_and_search , text=": درباره کتاب  " , fg_color=color_deep_blue,text_color="white", font=font_25 , bg_color="transparent").place(x=555 , y=55)
        self.entrysearch=CTkEntry(self.fram_all_books_and_search , placeholder_text="... نام کتاب ، نام نویسنده و " , width=250 , height=40 , font=font_20 , justify=CENTER)
        self.entrysearch.place(x=290 , y=50)

        self.btnsearch=CTkButton(self.fram_all_books_and_search ,width=200 , height=40, text="جست و جو" , corner_radius=5 , border_color=color_light_blue , fg_color=color_search_btn , hover_color=color_search_btn_hover , font=font_25 , command=self.search)
        self.btnsearch.place(x=40 , y=50)

        self.locked_entry()

#defs

    def cleantable(self):
        for item in self.tbl_show_book.get_children():
            self.tbl_show_book.delete((item))

    def table_show_book(self ):
        rep=Repository()
        resualt=rep.Read(Books)
        if len(resualt)>0:
            for item in resualt:
                self.tbl_show_book.insert('' , "end" , text="1" , values=[item.date_Book , item.janr_Book , item.writer_Book , item.name_Book , item.id] )


    def close_fram_add_book(self):
        self.fram_up_and_delete_book.place_forget()
        self.main_frame.place_forget()

    def delete_book(self):
        self.select_row = self.tbl_show_book.selection()
        if self.select_row:
            self.select_item = self.tbl_show_book.item(self.select_row)["values"]
            self.id = self.select_item[4]
            rep = Repository()
            resualt=rep.DeleteById(Books , self.id )
            if resualt==True:
                messagebox.showinfo("تایید","حذف کتاب مورد نظر با موفقیت انجام شد")
                self.cleantable()
                self.table_show_book()
                self.clear_all_entry()
                self.locked_entry()
            else:
                messagebox.showerror("خطا","حذف کتاب مورد نظر با خطا روبرو شد ")



    def TakeAndInsertonFrame(self , event):
       self.opened_entry()
       self.select_row = self.tbl_show_book.selection()
       if self.select_row:
            self.select_item = self.tbl_show_book.item(self.select_row)["values"]
            self.id=self.select_item[4]
            rep=Repository()
            resualt=rep.ReadById(Books , self.id)
            self.BookTitle.set(resualt.name_Book )
            self.janr.set(resualt.janr_Book)
            self.writer.set(resualt.writer_Book)
            self.publisher.set(resualt.publisher_Book)
            self.date.set(resualt.date_Book)
            self.shabak.set(resualt.shabak_Book)
            self.placename.set(resualt.salon_book)
            self.Ghafasenumber.set(resualt.ghafase_book)
            self.rownumber.set(resualt.row_book)


    def search(self):
        value=self.entrysearch.get()
        rep=Repository()
        resualt=rep.Search(Books  , value)
        self.cleantable()
        for item in resualt:
            self.tbl_show_book.insert('', "end", text="1",values=[item.date_Book, item.janr_Book, item.writer_Book, item.name_Book, item.id])

    def clear_all_entry(self):
        self.BookTitle.set("")
        self.janr.set("")
        self.writer.set("")
        self.publisher.set("")
        self.date.set("")
        self.shabak.set("")
        self.placename.set("")
        self.Ghafasenumber.set("")
        self.rownumber.set("")
    def locked_entry(self):
        self.entryBookTitle.configure(state=DISABLED)
        self.entryjanr.configure(state=DISABLED)
        self.entrywriter.configure(state=DISABLED)
        self.entrypublisher.configure(state=DISABLED)
        self.entrydate.configure(state=DISABLED)
        self.entryshabak.configure(state=DISABLED)
        self.entryplacename.configure(state=DISABLED)
        self.entryGhafasenumber.configure(state=DISABLED)
        self.entryrownumber.configure(state=DISABLED)

    def opened_entry(self):
        self.entryBookTitle.configure(state=NORMAL)
        self.entryjanr.configure(state=NORMAL)
        self.entrywriter.configure(state=NORMAL)
        self.entrypublisher.configure(state=NORMAL)
        self.entrydate.configure(state=NORMAL)
        self.entryshabak.configure(state=NORMAL)
        self.entryplacename.configure(state=NORMAL)
        self.entryGhafasenumber.configure(state=NORMAL)
        self.entryrownumber.configure(state=NORMAL)
    def up_books(self):
        self.select_row = self.tbl_show_book.selection()
        if self.select_row:
            self.select_item = self.tbl_show_book.item(self.select_row)["values"]
            self.id = self.select_item[4]
            rep = Repository()
            objold = rep.ReadById(Books, self.id)
            book_title = self.entryBookTitle.get()
            book_janr = self.entryjanr.get()
            book_writer = self.entrywriter.get()
            book_publisher = self.entrypublisher.get()
            book_date = self.entrydate.get()
            book_shabak = self.entryshabak.get()
            book_salon = self.entryplacename.get()
            book_ghafase = self.entryGhafasenumber.get()
            book_row = self.entryrownumber.get()
            objnew=Books(book_title, book_janr, book_writer, book_publisher, book_date, book_shabak, book_salon,
                                book_ghafase, book_row)

            resualt=rep.up_books(objold , objnew)
            if resualt == True:
                messagebox.showinfo("تایید" ,  "ویرایش با موفقیت انجام شد")
                self.cleantable()
                resualt = rep.Read(Books)
                if len(resualt) > 0:
                    for item in resualt:
                        self.tbl_show_book.insert('', "end", text="1",
                                                  values=[item.date_Book, item.janr_Book, item.writer_Book,
                                                          item.name_Book, item.id])
                self.clear_all_entry()
                self.locked_entry()
            else:
                messagebox.showerror("خطا" , "ویرایش با خطا مواجه شد")
                self.clear_all_entry()
                self.locked_entry()










