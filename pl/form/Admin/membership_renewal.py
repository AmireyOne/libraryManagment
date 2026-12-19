import customtkinter as cu
from customtkinter import *
import tkinter
from tkinter import ttk
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import Membership
from datetime import datetime , timedelta

class Frame_Membership_renewal():

    def frame_Membership_renewal(self, screen):

        self.name = StringVar()
        self.family = StringVar()
        self.nationalcode = StringVar()
        self.phonenumber = StringVar()
        self.homenumber = StringVar()
        self.paymony = StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_membership_renewal = CTkFrame(self.main_frame)
        self.frame_membership_renewal.configure(
            width=600,
            height=720,
            fg_color=color_deep_blue

        )
        self.frame_membership_renewal.place(x=100, y=100)

        self.lblsearch = CTkLabel(self.frame_membership_renewal, text=": کد ملی  ", fg_color=color_deep_blue,
                                  text_color="white", font=font_25, bg_color="transparent").place(x=360, y=55)
        self.entrysearch = CTkEntry(self.frame_membership_renewal, placeholder_text=" کد ملی را وارد کنید ",
                                    width=250, height=40, font=font_20, justify=CENTER)
        self.entrysearch.place(x=90 , y=50)

        self.btnsearch = CTkButton(self.frame_membership_renewal, width=200, height=40, text="جست و جو",
                                   corner_radius=5, border_color=color_light_blue, fg_color=color_search_btn,
                                   hover_color=color_search_btn_hover, font=font_25, command=self.search_nationalcode)
        self.btnsearch.place(x=200, y=150)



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











        # defs

    def close_fram_member_renewal(self):
        self.frame_membership_renewal.place_forget()
        self.main_frame.place_forget()

    def cleantable(self):
        for item in self.tbl_show_member.get_children():
            self.tbl_show_member.delete((item))

    def table_show_member(self):
        rep = Repository()
        resualt = rep.Read(Membership)
        if len(resualt) > 0:
            for item in resualt:
                self.tbl_show_member.insert('', "end", text="1", values=[item.phonenumber, item.nationalcode, item.family, item.name,  item.id])



    def Takevaluetabale(self, event):

        self.select_row = self.tbl_show_member.selection()
        if self.select_row:
            self.select_item = self.tbl_show_member.item(self.select_row)["values"]
            self.id = self.select_item[4]
            rep = Repository()
            resualt = rep.ReadById(Membership, self.id)

#             framrenewal

            self.framrenewal=CTkFrame(self.frame_membership_renewal  , width=400 , height=440 , corner_radius=20 , fg_color=color_light_blue)
            self.framrenewal.place_forget()
            self.framrenewal.place(x=100 , y=230)
            time = datetime.now() - timedelta(minutes=2)

            if resualt.time_membership>=time:

                self.vaziat=CTkLabel(self.framrenewal , text=": وضعیت عضویت "  , font=font_25).place(x=210 , y=50)
                self.vaziat1=CTkLabel(self.framrenewal , text="دارای عضویت" , text_color="#146d05" , font=font_25).place(x=80 , y=50)

                self.lblmony = CTkLabel(self.framrenewal, text=": حق عضویت سالانه ", font=font_25,
                                        text_color=color_deep_blue).place(x=110, y=150)

                self.entrymony = CTkEntry(self.framrenewal, width=220, font=font_20, justify='center',
                                          textvariable=self.paymony, state=DISABLED , fg_color=color_deep_blue , text_color="white")
                self.paymony.set("50000 تومان")
                self.entrymony.place(x=90, y=220)
                self.btnsearch = CTkButton(self.framrenewal, width=200, height=50, text="تمدید عضویت",
                                           corner_radius=5,  fg_color="#002e4e",
                                           hover_color=color_search_btn_hover, font=font_25, state=DISABLED )
                self.btnsearch.place(x=100, y=340)

            else:
                self.vaziat = CTkLabel(self.framrenewal, text= ": وضعیت عضویت ", font=font_25).place(x=210, y=50)
                self.vaziat1 = CTkLabel(self.framrenewal, text="نیاز به تمدید", text_color="red" , font=font_25).place(x=80, y=50)

                self.lblmony = CTkLabel(self.framrenewal, text=": حق عضویت سالانه ", font=font_25,
                                        text_color=color_deep_blue).place(x=110, y=150)

                self.entrymony = CTkEntry(self.framrenewal, width=220, font=font_20, justify='center',
                                          textvariable=self.paymony, state=DISABLED, fg_color=color_deep_blue,
                                          text_color="white")
                self.paymony.set("50000 تومان")
                self.entrymony.place(x=90, y=220)
                self.btnsearch = CTkButton(self.framrenewal, width=200, height=50, text="تمدید عضویت",
                                           corner_radius=5, fg_color="#006db9",
                                           hover_color=color_search_btn_hover, font=font_25, state=NORMAL , command=self.renewal)
                self.btnsearch.place(x=100, y=340)


    def search_nationalcode(self):
        value = self.entrysearch.get()
        rep = Repository()
        resualt = rep.Search_member_national(Membership, value)
        if resualt==False:
            messagebox.showerror("خطا" , "لطفا فقط کد ملی را وارد کنید")
        else:
            self.cleantable()
            for item in resualt:
                self.tbl_show_member.insert('', "end", text="1", values=[item.phonenumber, item.nationalcode, item.family, item.name, item.id])


    def renewal(self):
        self.framrenewal.place_forget()

        rep = Repository()
        objold = rep.ReadById(Membership, self.id)
        name = ""
        family = ""
        nationalcode =""
        phonenumber = ""
        homenumber = ""
        addres =""
        time_membership = datetime.now()
        objnew = Membership(name, family, nationalcode, phonenumber, homenumber, addres, time_membership)

        resualt=rep.renewal_member(objold , objnew)

        if resualt == True:

            messagebox.showinfo("تایید", "تمدید عضویت با موفقیت انجام شد")

            self.cleantable()
            resualt = rep.Read(Membership)
            if len(resualt) > 0:
                for item in resualt:
                    self.tbl_show_member.insert('', "end", text="1", values=[item.phonenumber, item.nationalcode, item.family, item.name, item.id])


        else:
            messagebox.showerror("خطا", "تمدید عضویت با خطا مواجه شد")
