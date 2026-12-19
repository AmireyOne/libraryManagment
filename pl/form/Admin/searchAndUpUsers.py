import customtkinter as cu
from customtkinter import *
import tkinter
from tkinter import ttk
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import Users , User
from datetime import datetime
from features.features import createPassword


class Frame_up_users():

    def frame_up_users(self, screen):

        self.name = StringVar()
        self.family = StringVar()
        self.nationalcode = StringVar()
        self.phonenumber = StringVar()
        self.homenumber = StringVar()
        self.salary = StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_up_users = CTkFrame(self.main_frame)
        self.frame_up_users.configure(
            width=600,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_up_users.place(x=100, y=25)

        self.lblmember = CTkLabel(self.frame_up_users, text="~ اطلاعات کاربر ~", font=font_25,
                                  text_color="white").place(x=210, y=20)

        self.lblusername = CTkLabel(self.frame_up_users, text=": نام", font=font_25, text_color="white").place(x=370,
                                                                                                               y=80)

        self.entryusername = CTkEntry(self.frame_up_users, textvariable=self.name, width=220, font=font_20)
        self.entryusername.configure(justify='center', )
        self.entryusername.place(x=120, y=80)

        self.lbluserfamily = CTkLabel(self.frame_up_users, text=": نام خانوادگی ", font=font_25,
                                      text_color="white").place(x=370, y=150)

        self.entryuserfamily = CTkEntry(self.frame_up_users, width=220, font=font_20, textvariable=self.family)
        self.entryuserfamily.configure(justify='center', )
        self.entryuserfamily.place(x=120, y=150)

        self.lblnationalcode = CTkLabel(self.frame_up_users, text=": کد ملی ", font=font_25, text_color="white").place(
            x=370, y=220)
        self.entrynationalcode = CTkEntry(self.frame_up_users, width=220, font=font_20, textvariable=self.nationalcode)
        self.entrynationalcode.configure(justify='center', )
        self.entrynationalcode.place(x=120, y=220)

        self.lblphoneuser = CTkLabel(self.frame_up_users, text=": تلفن همراه ", font=font_25, text_color="white").place(
            x=370, y=290)

        self.entryphonenumber = CTkEntry(self.frame_up_users, width=220, font=font_20, textvariable=self.phonenumber)
        self.entryphonenumber.configure(justify='center', )
        self.entryphonenumber.place(x=120, y=290)

        self.lblhomenumber = CTkLabel(self.frame_up_users, text=": تلفن منزل ", font=font_25, text_color="white").place(
            x=370, y=360)

        self.entryhomenumber = CTkEntry(self.frame_up_users, width=220, font=font_20, justify='center',
                                        textvariable=self.homenumber)
        self.entryhomenumber.place(x=120, y=360)

        self.lbladdres = CTkLabel(self.frame_up_users, text=": آدرس ", font=font_25, text_color="white").place(x=370,
                                                                                                               y=520)

        self.textaddres = CTkTextbox(self.frame_up_users, width=220, height=200, font=font_20, corner_radius=15,
                                     scrollbar_button_color=color_deep_blue, wrap=WORD)
        self.textaddres.place(x=120, y=430)
        self.textaddres.get(1.0, None)

        self.lblmony = CTkLabel(self.frame_up_users, text=": حقوق ماهانه ", font=font_25, text_color="white").place(
            x=370, y=670)

        self.entrysalary = CTkEntry(self.frame_up_users, width=220, font=font_20, justify='center',
                                    textvariable=self.salary)
        self.entrysalary.place(x=120, y=670)


        self.btnclear = CTkButton(self.frame_up_users, width=250, height=90, text=" حذف کاربر ", corner_radius=20,
                                  font=font_25, fg_color=color_delete_btn, text_color="black", command=self.delete_users ,
                                  hover_color=color_delete_btn_hover, )
        self.btnclear.place(x=40, y=730)

        self.btnrecord = CTkButton(self.frame_up_users, width=250, height=90, text=" ویرایش کاربر ",
                                   corner_radius=20, font=font_25, fg_color=color_up_btn, text_color="black"
                                   ,command=self.up_users,
                                   hover_color=color_up_btn_hover)
        self.btnrecord.place(x=310, y=730)






        # right_frame
        self.frame_search_users = CTkFrame(self.main_frame)
        self.frame_search_users.configure(
            width=950,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_search_users.place(x=720, y=25)

        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_search_users, width=40, height=40, corner_radius=10, text="",
                                  image=self.my_image, fg_color=color_deep_blue, command=self.close_fram_up_member
                                  )
        self.btnclose.place(x=880, y=15)

        # table
        self.tbl_show_users = ttk.Treeview(
            self.frame_search_users,
            columns=("c1", "c2", "c3", "c4", "c5"),
            height=28,
            show="headings"

        )
        self.tbl_show_users.place(x=25, y=115)

        self.tbl_show_users.column("#1", width=200, anchor=S)
        self.tbl_show_users.column("#2", width=200, anchor=S)
        self.tbl_show_users.column("#3", width=200, anchor=S)
        self.tbl_show_users.column("#4", width=200, anchor=S)
        self.tbl_show_users.column("#5", width=100, anchor=S)
        self.tbl_show_users.heading("#1", text="تلفن همراه")
        self.tbl_show_users.heading("#2", text="کد ملی")
        self.tbl_show_users.heading("#3", text="نام خانوادگی")
        self.tbl_show_users.heading("#4", text="نام ")
        self.tbl_show_users.heading("#5", text="آیدی")
        self.tbl_show_users.bind("<ButtonRelease-1>", self.TakeAndInsertonFrame)


        self.scroolbar_table = ttk.Scrollbar(
            self.tbl_show_users,
            orient='vertical',
        )
        self.tbl_show_users.configure(yscrollcommand=self.scroolbar_table.set)
        self.scroolbar_table.place(relx=1, rely=0, relheight=1, anchor='ne')
        self.table_show_user()
        self.locked_entry()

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


        #search
        self.lblsearch = CTkLabel(self.frame_search_users, text=": اطلاعات شخص  ", fg_color=color_deep_blue,
                                  text_color="white", font=font_25, bg_color="transparent").place(x=655, y=55)
        self.entrysearch = CTkEntry(self.frame_search_users, placeholder_text="... نام ، نام خانوادگی و ",
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrysearch.place(x=390, y=50)

        self.btnsearch = CTkButton(self.frame_search_users, width=200, height=40, text="جست و جو",
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_search_btn,
                                   hover_color=color_search_btn_hover, font=font_25,command=self.search )
        self.btnsearch.place(x=140, y=50)



    def close_fram_up_member(self):
        self.frame_search_users.place_forget()
        self.main_frame.place_forget()

    def cleantable(self):
        for item in self.tbl_show_users.get_children():
            self.tbl_show_users.delete((item))

    def table_show_user(self):
        rep = Repository()
        resualt = rep.Read(Users)
        if len(resualt) > 0:
            for item in resualt:
                self.tbl_show_users.insert('', "end", text="1",values=[item.phonenumber, item.nationalcode, item.family, item.name, item.id])


    def TakeAndInsertonFrame(self , event):
       self.opened_entry()
       self.select_row = self.tbl_show_users.selection()
       if self.select_row:
            self.select_item = self.tbl_show_users.item(self.select_row)["values"]
            self.id=self.select_item[4]
            rep=Repository()
            resualt=rep.ReadById(Users , self.id)
            self.name.set(resualt.name )
            self.family.set(resualt.family)
            self.nationalcode.set(resualt.nationalcode)
            self.phonenumber.set(resualt.phonenumber)
            self.homenumber.set(resualt.homenumber)
            self.textaddres.delete(1.0 , END)
            self.textaddres.insert(1.0 , resualt.addres)
            self.salary.set(resualt.salary)




    def search(self):
        value=self.entrysearch.get()
        rep=Repository()
        resualt=rep.Search_user(Users  , value)
        self.cleantable()
        for item in resualt:
            self.tbl_show_users.insert('', "end", text="1",values=[item.phonenumber, item.nationalcode, item.family, item.name, item.id])

    def clear_all_entry(self):
        self.name.set("")
        self.family.set("")
        self.nationalcode.set("")
        self.phonenumber.set("")
        self.homenumber.set("")
        self.salary.set("")
        self.textaddres.delete(1.0 , END)



    def locked_entry(self):
        self.entryusername.configure(state=DISABLED)
        self.entryuserfamily.configure(state=DISABLED)
        self.entrynationalcode.configure(state=DISABLED)
        self.entryphonenumber.configure(state=DISABLED)
        self.entryhomenumber.configure(state=DISABLED)
        self.textaddres.configure(state=DISABLED)
        self.entrysalary.configure(state=DISABLED)


    def opened_entry(self):
        self.entryusername.configure(state=NORMAL)
        self.entryuserfamily.configure(state=NORMAL)
        self.entrynationalcode.configure(state=NORMAL)
        self.entryphonenumber.configure(state=NORMAL)
        self.entryhomenumber.configure(state=NORMAL)
        self.textaddres.configure(state=NORMAL)
        self.entrysalary.configure(state=NORMAL)





    def up_users(self):
        self.select_row = self.tbl_show_users.selection()
        if self.select_row:
            self.select_item = self.tbl_show_users.item(self.select_row)["values"]
            self.id = self.select_item[4]
            rep = Repository()
            objold1 = rep.ReadById(Users, self.id)
            name = self.entryusername.get()
            family = self.entryuserfamily.get()
            nationalcode = self.entrynationalcode.get()
            phonenumber = self.entryphonenumber.get()
            homenumber = self.entryhomenumber.get()
            addres = self.textaddres.get(1.0, END)
            salary = self.entrysalary.get()


            objnew1 = Users(name, family, nationalcode, phonenumber, homenumber, addres, salary)

            resualt1 = rep.up_user(objold1, objnew1)
            if resualt1 == True:
                messagebox.showinfo("تایید", "ویرایش با موفقیت انجام شد")
                self.cleantable()
                resualt = rep.Read(Users)
                if len(resualt) > 0:
                    for item in resualt:
                        self.tbl_show_users.insert('', "end", text="1",
                                                    values=[item.phonenumber, item.nationalcode, item.family, item.name, item.id])


                self.clear_all_entry()
                self.locked_entry()
            else:
                messagebox.showerror("خطا", "ویرایش با خطا مواجه شد")
                self.clear_all_entry()
                self.locked_entry()

    def delete_users(self):
        self.select_row = self.tbl_show_users.selection()

        if self.select_row:
            self.select_item = self.tbl_show_users.item(self.select_row)["values"]
            self.id = self.select_item[4]
            resualt2=messagebox.askyesno("هشدار" , "آیا از حذف کاربر اطمینان دارید؟")
            if resualt2 == True:

                rep = Repository()
                resualt = rep.DeleteById_users(Users, self.id)
                if resualt == True :
                    messagebox.showinfo("تایید", "حذف کاربر مورد نظر با موفقیت انجام شد")
                    self.cleantable()
                    self.table_show_user()
                    self.clear_all_entry()
                    self.locked_entry()
                else:
                    messagebox.showerror("خطا", "حذف کاربر مورد نظر با خطا روبرو شد ")
