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



class Frame_up_user():

    def frame_up_user(self, screen):



        self.username=StringVar()
        self.passw=StringVar()
        self.passrepeat=StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_up_user = CTkFrame(self.main_frame)
        self.frame_up_user.configure(
            width=800,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_up_user.place(x=450, y=25)

        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_up_user, width=40, height=40, corner_radius=10, text="",
                                  image=self.my_image, fg_color=color_deep_blue, command=self.close_fram_up_user
                                  )
        self.btnclose.place(x=750, y=15)


        self.tbl_show_user = ttk.Treeview(
            self.frame_up_user,
            columns=("c1", "c2", "c3","c4" ),
            height=15,
            show="headings"

        )
        self.tbl_show_user.place(x=65, y=30)

        self.tbl_show_user.column("#1", width=200, anchor=S)
        self.tbl_show_user.column("#2", width=200, anchor=S)
        self.tbl_show_user.column("#3", width=200, anchor=S)
        self.tbl_show_user.column("#4", width=70, anchor=S)
        self.tbl_show_user.heading("#1", text="نام کاربری")
        self.tbl_show_user.heading("#2", text="نام خانوادگی ")
        self.tbl_show_user.heading("#3", text="نام ")
        self.tbl_show_user.heading("#4", text="آیدی ")
        self.tbl_show_user.bind("<ButtonRelease-1>", self.TakeAndInsertonFrame)

        self.scroolbar_table = ttk.Scrollbar(
            self.tbl_show_user,
            orient='vertical',
        )
        self.tbl_show_user.configure(yscrollcommand=self.scroolbar_table.set)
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

        self.table_show_user()

        self.entryusername = CTkEntry(self.frame_up_user, textvariable=self.username,
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entryusername.place(x=160, y=500)

        self.entrypaas = CTkEntry(self.frame_up_user,  textvariable=self.passw,
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrypaas.place(x=160, y=570)

        self.entrypassrepeat = CTkEntry(self.frame_up_user,  textvariable=self.passrepeat,
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrypassrepeat.place(x=160, y=640)

        self.lblusername = CTkLabel(self.frame_up_user, text=": نام کاربری  ", fg_color=color_deep_blue,
                               text_color="white", font=font_25, bg_color="transparent").place(x=425, y=505)
        self.lblpassw = CTkLabel(self.frame_up_user, text=": رمز عبور ", fg_color=color_deep_blue,
                               text_color="white", font=font_25, bg_color="transparent").place(x=425, y=575)
        self.lblpassrep = CTkLabel(self.frame_up_user, text=": تکرار رمز عبور  ", fg_color=color_deep_blue,
                               text_color="white", font=font_25, bg_color="transparent").place(x=425, y=645)

        self.btnup = CTkButton(self.frame_up_user, width=200, height=70, text=" ویرایش ", text_color="black" , command=self.up_user,
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_up_btn,
                                   hover_color=color_search_btn_hover, font=font_25,)
        self.btnup.place(x=410, y=720)

        self.btndel = CTkButton(self.frame_up_user, width=200, height=70, text="حذف",  text_color="black" , command=self.deleteuser,
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_delete_btn,
                                   hover_color=color_search_btn_hover, font=font_25,)
        self.btndel.place(x=190, y=720)




        #defs
    def close_fram_up_user(self):
        self.frame_up_user.place_forget()
        self.main_frame.place_forget()

    def cleantable(self):
        for item in self.tbl_show_user.get_children():
            self.tbl_show_user.delete((item))

    def table_show_user(self):
        rep = Repository()
        resualt = rep.Read(User)
        if len(resualt) > 0:
            for item in resualt:
                if item.role != 1 :
                    self.tbl_show_user.insert('', "end", text="1",values=[ item.username, item.family, item.name, item.id])

    def up_user(self):
        self.select_row = self.tbl_show_user.selection()
        if self.select_row:
            self.select_item = self.tbl_show_user.item(self.select_row)["values"]
            self.id = self.select_item[3]
            rep = Repository()

            objold2= rep.ReadById(User , self.id)

            username = self.entryusername.get()
            password = createPassword(self.passw.get())
            objnew2 = User(name="" , family="" ,  username=username , password=password)


            resualt2= rep.up_userpass(objold2 , objnew2)
            if  resualt2==True:
                messagebox.showinfo("تایید", "ویرایش با موفقیت انجام شد")
                self.cleantable()
                self.table_show_user()
                self.username.set("")
                self.passrepeat.set("")
                self.passw.set("")
            else:
                messagebox.showerror("خطا", "ویرایش با خطا مواجه شد")

    def deleteuser(self):
        self.select_row = self.tbl_show_user.selection()

        if self.select_row:
            self.select_item = self.tbl_show_user.item(self.select_row)["values"]
            self.id = self.select_item[3]
            resualt2=messagebox.askyesno("هشدار" , "آیا از حذف کاربر اطمینان دارید؟")
            if resualt2 == True:

                rep = Repository()
                resualt1=rep.DeleteById_users(User , self.id)
                if resualt1 == True:
                    messagebox.showinfo("تایید", "حذف کاربر مورد نظر با موفقیت انجام شد")
                    self.cleantable()
                    self.table_show_user()
                    self.username.set("")
                    self.passrepeat.set("")
                    self.passw.set("")

                else:
                    messagebox.showerror("خطا", "حذف کاربر مورد نظر با خطا روبرو شد ")

    def TakeAndInsertonFrame(self , event):

       self.select_row = self.tbl_show_user.selection()
       if self.select_row:
            self.select_item = self.tbl_show_user.item(self.select_row)["values"]
            self.id=self.select_item[3]
            rep=Repository()
            resualt=rep.ReadById(User , self.id)
            self.username.set(resualt.username)

