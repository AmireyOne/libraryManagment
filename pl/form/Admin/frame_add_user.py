from customtkinter import *
import customtkinter as cu
from fontAndcolor.fontAndcolorAndimg import *
from tkinter import messagebox
from dal.Repository import Repository
from be.classes import  Users , User
from features.features import createPassword




class Frame_add_user():

    def frame_Add_user(self, screen):

        self.name = StringVar()
        self.family = StringVar()
        self.nationalcode = StringVar()
        self.phonenumber = StringVar()
        self.homenumber = StringVar()
        self.salary = StringVar()



        self.main_frame = CTkFrame(screen, width=1700, height=900, fg_color="#b9c5f3")
        self.main_frame.place(x=0, y=0)

        self.frame_add_user = CTkFrame(self.main_frame)
        self.frame_add_user.configure(
            width=600,
            height=850,
            fg_color=color_deep_blue

        )
        self.frame_add_user.place(x=580, y=25)

        self.lbluser = CTkLabel(self.frame_add_user, text="~ اطلاعات کاربر جدید ~", font=font_25, text_color="white").place(x=210,y=20)


        self.lblusername = CTkLabel(self.frame_add_user, text=": نام", font=font_25, text_color="white").place(  x=370, y=80)

        self.entryusername = CTkEntry(self.frame_add_user, textvariable=self.name, width=220, font=font_20)
        self.entryusername.bind("<Return>", self.focusSetting1)
        self.entryusername.configure(justify='center', )
        self.entryusername.place(x=120, y=80)


        self.lbluserfamily = CTkLabel(self.frame_add_user, text=": نام خانوادگی ", font=font_25, text_color="white").place(x=370,y=150)

        self.entryuserfamily = CTkEntry(self.frame_add_user,  width=220, font=font_20,  textvariable=self.family)
        self.entryuserfamily.bind("<Return>", self.focusSetting2)
        self.entryuserfamily.configure(justify='center', )
        self.entryuserfamily.place(x=120, y=150)


        self.lblnationalcode = CTkLabel(self.frame_add_user, text=": کد ملی ", font=font_25, text_color="white").place(x=370,y=220)
        self.entrynationalcode = CTkEntry(self.frame_add_user, width=220, font=font_20, textvariable=self.nationalcode)
        self.entrynationalcode.bind("<Return>", self.focusSetting3)
        self.entrynationalcode.configure(justify='center', )
        self.entrynationalcode.place(x=120, y=220)



        self.lblphoneuser = CTkLabel(self.frame_add_user, text=": تلفن همراه ", font=font_25, text_color="white").place(x=370,  y=290)

        self.entryphonenumber = CTkEntry(self.frame_add_user,  width=220,font=font_20, textvariable=self.phonenumber)
        self.entryphonenumber.bind("<Return>", self.focusSetting4)
        self.entryphonenumber.configure(justify='center', )
        self.entryphonenumber.place(x=120, y=290)


        self.lblhomenumber = CTkLabel(self.frame_add_user, text=": تلفن منزل ", font=font_25, text_color="white").place(x=370,y=360)

        self.entryhomenumber = CTkEntry(self.frame_add_user,  width=220, font=font_20,justify='center', textvariable=self.homenumber)
        self.entryhomenumber.bind("<Return>", self.focusSetting5)
        self.entryhomenumber.place(x=120, y=360)


        self.lbladdres = CTkLabel(self.frame_add_user, text=": آدرس ", font=font_25, text_color="white").place(x=370,y=520)

        self.textaddres = CTkTextbox(self.frame_add_user, width=220, height=200, font=font_20,corner_radius=15 , scrollbar_button_color=color_deep_blue , wrap=WORD)
        self.textaddres.bind("<Return>", self.focusSetting6)
        self.textaddres.place(x=120, y=430)
        self.textaddres.get(1.0, None)

        self.lblmony = CTkLabel(self.frame_add_user, text=": حقوق ماهانه ", font=font_25,  text_color="white").place(x=370, y=670)

        self.entrysalary = CTkEntry(self.frame_add_user, width=220, font=font_20, justify='center', textvariable=self.salary  )
        self.entrysalary.place(x=120 , y=670)


        self.btnrecord = CTkButton(self.frame_add_user, width=250, height=90, text=" مرحله بعد ", corner_radius=20,font=font_25, fg_color=color_accept_btn, text_color="black", hover_color=color_accept_btn_hover)
        self.btnrecord.bind("<ButtonRelease-1>", self.get_username)
        self.btnrecord.place(x=310, y=730)


        self.btnclear = CTkButton(self.frame_add_user, width=250, height=90, text=" پاک کردن همه ", corner_radius=20, font=font_25, fg_color=color_delete_btn,text_color="black", hover_color=color_delete_btn_hover,command=self.clear_user )
        self.btnclear.place(x=40, y=730)


        self.my_image = cu.CTkImage(light_image=Image.open("./img/close1.png"), size=(40, 40))
        self.btnclose = CTkButton(self.frame_add_user, width=40, height=40, corner_radius=10, text="",
                                  image=self.my_image, fg_color=color_deep_blue,command=self.close_fram_add_member
                                  )
        self.btnclose.place(x=540, y=15)

    def clear_user(self):
        self.name.set("")
        self.family.set("")
        self.nationalcode.set("")
        self.phonenumber.set("")
        self.homenumber.set("")
        self.textaddres.delete(1.0 , END)
        self.entryusername.focus_set()
    def existnationalcode(self):
        rep=Repository()
        nationalcode = self.nationalcode.get()
        for item in rep.Read(Users):
            if item.nationalcode == nationalcode:
                messagebox.showerror("خطا" , "این کاربر از قبل دارای عضویت است ")
                return False
            else:
                return True

    def get_username(self , event):
        self.frame_add_user.place_forget()
        self.loginFrame = CTkFrame(
            self.main_frame, width=600, height=650, fg_color=color_deep_blue, corner_radius=20
        )
        self.loginFrame.place(x=530, y=100)
        self.lblmanagment = CTkLabel(
            self.loginFrame,
            text="~ ثبت نام کاربر ~",
            font=font_25,
            text_color="white"

        ).place(x=215, y=20)

        self.rolefield = CTkComboBox(
            self.loginFrame,
            width=250,
            corner_radius=5,
            border_width=0,
            font=font_20,
            justify=CENTER,
            values=["کاربر کتابخانه"]
        )
        self.rolefield.place(x=175, y=150)

        self.usernameField = CTkEntry(
            self.loginFrame,
            width=250,
            corner_radius=5,
            border_width=0,
            font=font_20,
            justify=CENTER,
            placeholder_text="نام کاربری",
            placeholder_text_color="#606060",
        )
        self.usernameField.place(x=175, y=250)

        self.passwordField = CTkEntry(
            self.loginFrame,
            width=250,
            corner_radius=5,
            border_width=0,
            font=font_20,
            justify=CENTER,
            placeholder_text="رمز عبور",
            placeholder_text_color="#606060",
        )
        self.passwordField.place(x=175, y=350)

        self.passwordFieldrepeat = CTkEntry(
            self.loginFrame,
            width=250,
            corner_radius=5,
            border_width=0,
            font=font_20,
            justify=CENTER,
            placeholder_text="تکرار رمز عبور",
            placeholder_text_color="#606060",
        )
        self.passwordFieldrepeat.place(x=175, y=450)

        self.Button = CTkButton(
            self.loginFrame,
            text="ثبت کاربر",
            font=font_25,
            width=120,
            height=40,
            fg_color="#00aaff",
            command=self.add_user,
        )
        self.Button.place(x=240, y=540)

        self.btnclose = CTkButton(self.loginFrame, width=40, height=40, corner_radius=10, text="", image=self.my_image, fg_color=color_deep_blue, command=self.close_fram_getusername )


        self.btnclose.place(x=540, y=15)


    def add_user(self ):
        rep=Repository()
        pas = self.passwordField.get()
        pasrep =self.passwordFieldrepeat.get()

        if pas == pasrep:

            role=3
            username=self.usernameField.get()
            password = createPassword(self.passwordField.get())

            name = self.name.get()
            family = self.family.get()
            nationalcode = self.nationalcode.get()
            phone = self.phonenumber.get()
            homenumber = self.homenumber.get()
            salary = self.salary.get()
            addres = self.textaddres.get(1.0, END)


            obj1=User(name , family , username , password , role)
            obj=Users(name ,family , nationalcode , phone , homenumber , addres , salary)
            if name != "" and family != "" and nationalcode != "" and phone != "" and homenumber != "" and addres != "" :
                if name != "0" and family != "0" and nationalcode != "0" and phone != "0" and homenumber != "0" and addres != "0":

                    resualt2=rep.Add(obj)
                    resualt1=rep.Add(obj1)
                    if resualt2==True and resualt1==True:
                        messagebox.showinfo("تاید","کاربر جدید با موفقیت افزوده شد")
                        self.clear_user()
                    else:
                        messagebox.showerror("خطا" , "مشکلی در ثبت عضویت پیش آمد")
                else:
                    messagebox.showerror("خطا", "فیلد ها را به صورت صحیح و غیر صفر پر کنید")
            else:
                messagebox.showerror("خطا", "تمامی فیلد ها را پر کنید")
        else:
            messagebox.showerror("خطا", "تکرار رمز عبور را به صورت صحیح وارد کنید")

    def close_fram_add_member(self):
        self.frame_add_user.place_forget()
        self.main_frame.place_forget()

    def focusSetting1(self, event):
        self.entryuserfamily.focus_set()

    def focusSetting2(self, event):
        self.entrynationalcode.focus_set()

    def focusSetting3(self, event):
        self.entryphonenumber.focus_set()

    def focusSetting4(self, event):
        self.entryhomenumber.focus_set()

    def focusSetting5(self, event):
        self.textaddres.focus_set()

    def focusSetting6(self, event):
        self.entrysalary.focus_set()

    def close_fram_getusername(self):
       self.loginFrame.place_forget()
       self.frame_add_user.place(x=580, y=25)