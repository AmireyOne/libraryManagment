from customtkinter import *
import customtkinter as cu
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import  Membership
from jdatetime import datetime , JalaliToGregorian
import datetime as dt



class Frame_add_Membership():

    def frame_Add_Membership(self, screen):

        self.name = StringVar()
        self.family = StringVar()
        self.nationalcode = StringVar()
        self.phonenumber = StringVar()
        self.homenumber = StringVar()
        self.paymony = StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_add_membership = CTkFrame(self.main_frame)
        self.frame_add_membership.configure(
            width=600,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_add_membership.place(x=580, y=25)

        self.lblmember = CTkLabel(self.frame_add_membership, text="~ اطلاعات عضو جدید ~", font=font_25, text_color="white").place(x=210,y=20)


        self.lblname = CTkLabel(self.frame_add_membership, text=": نام", font=font_25, text_color="white").place(  x=370, y=80)

        self.entryname = CTkEntry(self.frame_add_membership, textvariable=self.name, width=220, font=font_20)
        self.entryname.bind("<Return>", self.focusSetting1)
        self.entryname.configure(justify='center', )
        self.entryname.place(x=120, y=80)


        self.lblfamily = CTkLabel(self.frame_add_membership, text=": نام خانوادگی ", font=font_25, text_color="white").place(x=370,y=150)

        self.entryfamily = CTkEntry(self.frame_add_membership,  width=220, font=font_20,  textvariable=self.family)
        self.entryfamily.bind("<Return>", self.focusSetting2)
        self.entryfamily.configure(justify='center', )
        self.entryfamily.place(x=120, y=150)


        self.lblnationalcode = CTkLabel(self.frame_add_membership, text=": کد ملی ", font=font_25, text_color="white").place(x=370,y=220)

        self.entrynationalcode = CTkEntry(self.frame_add_membership, width=220, font=font_20, textvariable=self.nationalcode)
        self.entrynationalcode.bind("<Return>", self.focusSetting3)
        self.entrynationalcode.configure(justify='center', )
        self.entrynationalcode.place(x=120, y=220)



        self.lblpublisher = CTkLabel(self.frame_add_membership, text=": تلفن همراه ", font=font_25, text_color="white").place(x=370,  y=290)

        self.entryphonenumber = CTkEntry(self.frame_add_membership,  width=220,font=font_20, textvariable=self.phonenumber)
        self.entryphonenumber.bind("<Return>", self.focusSetting4)
        self.entryphonenumber.configure(justify='center', )
        self.entryphonenumber.place(x=120, y=290)


        self.lblhomenumber = CTkLabel(self.frame_add_membership, text=": تلفن منزل ", font=font_25, text_color="white").place(x=370,y=360)

        self.entryhomenumber = CTkEntry(self.frame_add_membership,  width=220, font=font_20,justify='center', textvariable=self.homenumber)
        self.entryhomenumber.bind("<Return>", self.focusSetting5)
        self.entryhomenumber.place(x=120, y=360)


        self.lbladdres = CTkLabel(self.frame_add_membership, text=": آدرس ", font=font_25, text_color="white").place(x=370,y=490)

        self.textaddres = CTkTextbox(self.frame_add_membership, width=220 , height=200, font=font_20,corner_radius=15 , scrollbar_button_color=color_deep_blue , wrap=WORD)
        self.textaddres.bind("<Return>", self.focusSetting6)
        self.textaddres.place(x=120, y=430)
        self.textaddres.get(1.0, None)

        self.lblmony = CTkLabel(self.frame_add_membership, text=": حق عضویت سالانه ", font=font_25,  text_color="white").place(x=370, y=670)

        self.entrymony = CTkEntry(self.frame_add_membership, width=220, font=font_20, justify='center', textvariable=self.paymony , state=DISABLED)
        self.paymony.set("50000 تومان")
        self.entrymony.place(x=120 , y=670)


        self.btnrecord = CTkButton(self.frame_add_membership, width=250, height=90, text=" ثبت عضویت ", corner_radius=20,font=font_25, fg_color=color_accept_btn, text_color="black", hover_color=color_accept_btn_hover)
        self.btnrecord.bind("<ButtonRelease-1>", self.add_membership)
        self.btnrecord.place(x=310, y=730)


        self.btnclear = CTkButton(self.frame_add_membership, width=250, height=90, text=" پاک کردن همه ", corner_radius=20, font=font_25, fg_color=color_delete_btn,text_color="black", hover_color=color_delete_btn_hover,command=self.clear_member )
        self.btnclear.place(x=40, y=730)


        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_add_membership, width=40, height=40, corner_radius=10, text="",
                                  image=self.my_image, fg_color=color_deep_blue,command=self.close_fram_add_member
                                  )
        self.btnclose.place(x=540, y=15)

    def clear_member(self):
        self.name.set("")
        self.family.set("")
        self.nationalcode.set("")
        self.phonenumber.set("")
        self.homenumber.set("")
        self.textaddres.delete(1.0 , END)
        self.entryname.focus_set()
    def existnationalcode(self):
        rep=Repository()
        nationalcode = self.nationalcode.get()
        for item in rep.Read(Membership):
            if item.nationalcode == nationalcode:
                messagebox.showerror("خطا" , "این عضو از قبل دارای عضویت است ")
                return False
            else:
                return True


    def add_membership(self , event):
        rep=Repository()
        time=dt.datetime.today()
        # dd=int(time.day)
        # mm=int(time.month)
        # yyyy=int(time.year)
        print(time)
        name = self.name.get()
        family = self.family.get()
        nationalcode = self.nationalcode.get()
        phone = self.phonenumber.get()
        homenumber = self.homenumber.get()
        addres = self.textaddres.get(1.0, END)
        resualt=self.existnationalcode()
        print(resualt)
        if resualt == True:
            obj=Membership(name ,family , nationalcode , phone , homenumber , addres , time)
            if name != "" and family != "" and nationalcode != "" and phone != "" and homenumber != "" and addres != "" :
                if name != "0" and family != "0" and nationalcode != "0" and phone != "0" and homenumber != "0" and addres != "0":

                    resualt=rep.Add(obj)
                    if resualt==True:
                        messagebox.showinfo("تاید","عضو جدید با موفقیت افزوده شد")
                        self.clear_member()
                    else:
                        messagebox.showerror("خطا" , "مشکلی در ثبت عضویت پیش آمد")
                else:
                    messagebox.showerror("خطا", "فیلد ها را به صورت صحیح و غیر صفر پر کنید")
            else:
                messagebox.showerror("خطا", "تمامی فیلد ها را پر کنید")

    def close_fram_add_member(self):
        self.frame_add_membership.place_forget()
        self.main_frame.place_forget()

    def focusSetting1(self, event):
        self.entryfamily.focus_set()

    def focusSetting2(self, event):
        self.entrynationalcode.focus_set()

    def focusSetting3(self, event):
        self.entryphonenumber.focus_set()

    def focusSetting4(self, event):
        self.entryhomenumber.focus_set()

    def focusSetting5(self, event):
        self.textaddres.focus_set()

    def focusSetting6(self, event):
        self.add_membership(self)


