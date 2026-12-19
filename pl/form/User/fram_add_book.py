from customtkinter import *
import customtkinter as cu
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import  Books

class Frame_add_book():

    def Fram_add_book(self, screen):

        self.BookTitle = StringVar()
        self.janr = StringVar()
        self.writer = StringVar()
        self.publisher = StringVar()
        self.day = StringVar()
        self.month = StringVar()
        self.year = StringVar()
        self.shabak = StringVar()
        self.placename = StringVar()
        self.Ghafasenumber = StringVar()
        self.rownumber = StringVar()

        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_add_book = CTkFrame(self.main_frame)
        self.frame_add_book.configure(
            width=900,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_add_book.place(x=400, y=25)

        self.lblbook = CTkLabel(self.frame_add_book, text="اطلاعات کتاب", font=font_25, text_color="white").place(x=400,
                                                                                                                  y=20)

        self.lblBookTitle = CTkLabel(self.frame_add_book, text=": نام کتاب ", font=font_25, text_color="white").place(x=780,
                                                                                                                      y=80)
        self.entryBookTitle = CTkEntry(self.frame_add_book, textvariable=self.BookTitle,
                                       placeholder_text="نام کتاب را وارد کنید ", width=220, font=font_20)
        self.entryBookTitle.bind("<Return>", self.focusSetting1)
        self.entryBookTitle.configure(justify='center', )
        self.entryBookTitle.place(x=505, y=80)

        self.lbljanr = CTkLabel(self.frame_add_book, text=": ژانر ", font=font_25, text_color="white").place(x=350, y=80)
        self.entryjanr = CTkEntry(self.frame_add_book, placeholder_text=" ژانر را وارد کنید ", width=220, font=font_20,
                                  textvariable=self.janr)
        self.entryjanr.bind("<Return>", self.focusSetting2)
        self.entryjanr.configure(justify='center', )
        self.entryjanr.place(x=70, y=80)

        self.lblwriter = CTkLabel(self.frame_add_book, text=": نام نویسنده ", font=font_25, text_color="white").place(x=780,
                                                                                                                      y=150)
        self.entrywriter = CTkEntry(self.frame_add_book, placeholder_text="نام نویسنده را وارد کنید ", width=220,
                                    font=font_20, textvariable=self.writer)
        self.entrywriter.bind("<Return>", self.focusSetting3)
        self.entrywriter.configure(justify='center', )
        self.entrywriter.place(x=505, y=150)

        self.lblpublisher = CTkLabel(self.frame_add_book, text=": ناشر ", font=font_25, text_color="white").place(x=350,
                                                                                                                  y=150)
        self.entrypublisher = CTkEntry(self.frame_add_book, placeholder_text="نام ناشر را وارد کنید ", width=220,
                                       font=font_20, textvariable=self.publisher)
        self.entrypublisher.bind("<Return>", self.focusSetting4)
        self.entrypublisher.configure(justify='center', )
        self.entrypublisher.place(x=70, y=150)

        self.lbldate = CTkLabel(self.frame_add_book, text=": تاریخ انتشار ", font=font_25, text_color="white").place(x=770,
                                                                                                                     y=220)
        self.entryday = CTkEntry(self.frame_add_book, placeholder_text=" روز ", width=80, font=font_20, justify='center',
                                 textvariable=self.day)
        self.entryday.bind("<Return>", self.focusSetting5)
        self.entryday.place(x=680, y=220)

        self.entrymonth = CTkEntry(self.frame_add_book, placeholder_text=" ماه ", width=80, font=font_20, justify='center',
                                   textvariable=self.month)
        self.entrymonth.bind("<Return>", self.focusSetting6)
        self.entrymonth.place(x=590, y=220)

        self.entryyear = CTkEntry(self.frame_add_book, placeholder_text=" سال ", width=80, font=font_20, justify='center',
                                  textvariable=self.year)
        self.entryyear.bind("<Return>", self.focusSetting7)
        self.entryyear.place(x=500, y=220)

        self.lblshabak = CTkLabel(self.frame_add_book, text=": شماره شابک ", font=font_25, text_color="white").place(x=350,
                                                                                                                     y=220)
        self.entryshabak = CTkEntry(self.frame_add_book, placeholder_text="شماره شابک را وارد کنید ", width=220,
                                    font=font_20, textvariable=self.shabak)
        self.entryshabak.bind("<Return>", self.focusSetting8)
        self.entryshabak.configure(justify='center', )
        self.entryshabak.place(x=70, y=220)

        self.lblplace = CTkLabel(self.frame_add_book, text="محل قرارگیری", font=font_25, text_color="white").place(x=400,
                                                                                                                   y=320)

        self.lblplacename = CTkLabel(self.frame_add_book, text=": نام سالن  ", font=font_25, text_color="white").place(
            x=500, y=400)
        self.entryplacename = CTkEntry(self.frame_add_book, placeholder_text="نام سالن را وارد کنید ", width=220,
                                       font=font_20, textvariable=self.placename)
        self.entryplacename.bind("<Return>", self.focusSetting9)
        self.entryplacename.configure(justify='center', )
        self.entryplacename.place(x=250, y=400)

        self.lblGhafasenumber = CTkLabel(self.frame_add_book, text=": شماره قفسه ", font=font_25, text_color="white").place(
            x=500, y=480)
        self.entryGhafasenumber = CTkEntry(self.frame_add_book, placeholder_text="شماره قفسه را وارد کنید ", width=220,
                                           font=font_20, textvariable=self.Ghafasenumber)
        self.entryGhafasenumber.bind("<Return>", self.focusSetting10)

        self.entryGhafasenumber.configure(justify='center', )
        self.entryGhafasenumber.place(x=250, y=480)

        self.lblrownumber = CTkLabel(self.frame_add_book, text=": شماره ردیف ", font=font_25, text_color="white").place(
            x=500, y=560)
        self.entryrownumber = CTkEntry(self.frame_add_book, placeholder_text="شماره ردیف را وارد کنید ", width=220,
                                       font=font_20, textvariable=self.rownumber)
        self.entryrownumber.bind("<Return>", self.focusSetting11)
        self.entryrownumber.configure(justify='center', )
        self.entryrownumber.place(x=250, y=560)

        self.btnrecord = CTkButton(self.frame_add_book, width=250, height=90, text=" ثبت کتاب ", corner_radius=20,
                                   font=font_25, fg_color=color_accept_btn, text_color="black",
                                   hover_color=color_accept_btn_hover)
        self.btnrecord.bind("<ButtonRelease-1>", self.add_book_db)
        self.btnrecord.place(x=480, y=680)

        self.btnclear = CTkButton(self.frame_add_book, width=250, height=90, command=self.clear_all_entry,
                                  text=" پاک کردن همه ", corner_radius=20, font=font_25, fg_color=color_delete_btn,
                                  text_color="black", hover_color=color_delete_btn_hover, )
        self.btnclear.place(x=210, y=680)
        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_add_book, width=40, height=40, corner_radius=10, text="",image=self.my_image,fg_color=color_deep_blue
                                 , command=self.close_fram_add_book)
        self.btnclose.place(x=840, y=15)
        self.entryBookTitle.focus_set()

    def close_fram_add_book(self):
        self.frame_add_book.place_forget()
        self.main_frame.place_forget()


    def clear_all_entry(self):
        self.BookTitle.set("")
        self.janr.set("")
        self.writer.set("")
        self.publisher.set("")
        self.day.set("")
        self.month.set("")
        self.year.set("")
        self.shabak.set("")
        self.placename.set("")
        self.Ghafasenumber.set("")
        self.rownumber.set("")
        self.entryBookTitle.focus_set()


    def add_book_db(self, event):
        book_title = self.entryBookTitle.get()
        book_janr = self.entryjanr.get()
        book_writer = self.entrywriter.get()
        book_publisher = self.entrypublisher.get()
        book_day = self.entryday.get()
        book_month = self.entrymonth.get()
        book_year = self.entryyear.get()
        book_date = "'" + book_year + "' / '" + book_month + "' / '" + book_day + "'"
        book_shabak = self.entryshabak.get()
        book_salon = self.entryplacename.get()
        book_ghafase = self.entryGhafasenumber.get()
        book_row = self.entryrownumber.get()

        if book_title != "" and book_janr != "" and book_writer != "" and book_publisher != "" and book_shabak != "" and book_salon != "" and book_ghafase != 0 and book_row != 0:
            if str(book_day) != "" and str(book_month) != "" and str(book_year) != "" and str(book_day) != "0" and str(
                    book_month) != "0" and str(book_year) != "0":
                if str(book_ghafase) != "" and str(book_row) != "" and str(book_ghafase) != "0" and str(book_row) != "0":
                    obj = Books(book_title, book_janr, book_writer, book_publisher, book_date, book_shabak, book_salon,
                                book_ghafase, book_row)
                    rep = Repository()
                    resualt = rep.Add(obj)
                    if resualt == True:
                        messagebox.showinfo("تایید", " کتاب مورد نظر با موفقیت ثبت شد .")
                        self.clear_all_entry()
                        self.entryBookTitle.focus_set()
                    else:
                        messagebox.showerror("خطا", "ثبت کتاب مورد نظر با خطا روبرو شد .")
                else:
                    messagebox.showerror("خطا", "لطفا فیلد های شماره قفسه و شماره ردیف را به صورت صحیح و عددی وارد کنید ")
            else:
                messagebox.showerror("خطا", "لطفا تاریخ انتشار را به صورت صحیح و عددی وارد کنید")
        else:
            messagebox.showerror("خطا", "لطفا تمام فیلد ها را پر کنید")


    def focusSetting1(self, event):
        self.entryjanr.focus_set()


    def focusSetting2(self, event):
        self.entrywriter.focus_set()


    def focusSetting3(self, event):
        self.entrypublisher.focus_set()


    def focusSetting4(self, event):
        self.entryday.focus_set()


    def focusSetting5(self, event):
        self.entrymonth.focus_set()


    def focusSetting6(self, event):
        self.entryyear.focus_set()


    def focusSetting7(self, event):
        self.entryshabak.focus_set()


    def focusSetting8(self, event):
        self.entryplacename.focus_set()


    def focusSetting9(self, event):
        self.entryGhafasenumber.focus_set()


    def focusSetting10(self, event):
        self.entryrownumber.focus_set()


    def focusSetting11(self, event):
        self.add_book_db(self)
