from sqlalchemy.orm import Session , sessionmaker
from sqlalchemy import create_engine
from tkinter import messagebox
from features import store

engine=create_engine(store.store["connecton"])
Sessions=sessionmaker(bind=engine)
session=Sessions()


class Repository():
    def Add(self , obj):
        session.add(obj)
        session.commit()
        return True

    def Read(self, obj):
        result = session.query(obj).all()
        return result

    def ReadById(self , obj , id):
        resualt = session.query(obj).filter(obj.id == id).first()
        return resualt

    def Delete(self, obj):
        resualt = messagebox.askyesno("هشدار", "آیا از حذف این مورد اطمینان دارید؟")
        if resualt == True:
            session.delete(obj)
            session.commit()
            return True
        else:
            return False

    def Delete_book(self, obj):
            session.delete(obj)
            session.commit()
            return True


    def DeleteById(self , obj , id):
        resualt=self.ReadById(obj , id)
        resualt=self.Delete(resualt)
        if resualt== True:
            return True
        else:
            return False

    def DeleteById_Book_loan(self, obj, id):
        resualt1 = self.ReadById(obj, id)
        resualt = self.Delete_book(resualt1)
        if resualt == True:
            return True
        else:
            return False

    def DeleteById_users(self, obj, id):
        resualt1 = self.ReadById(obj, id)
        resualt = self.Delete_book(resualt1)
        if resualt == True:
            return True
        else:
            return False

    def Search(self , TableName  , search):
        result = session.query(TableName).filter((TableName.name_Book.like(f"%{search}%")) |
                                                 (TableName.writer_Book.like(f"%{search}%")) |
                                                 (TableName.janr_Book.like(f"%{search}%")) |
                                                 (TableName.publisher_Book.like(f"%{search}%")) |
                                                 (TableName.shabak_Book.like(f"%{search}%")))


        return result

    def Search_member(self , TableName  , search):
        result = session.query(TableName).filter((TableName.name.like(f"%{search}%")) |
                                                 (TableName.family.like(f"%{search}%")) |
                                                 (TableName.nationalcode.like(f"%{search}%")) |
                                                 (TableName.phonenumber.like(f"%{search}%")) |
                                                 (TableName.homenumber.like(f"%{search}%")))

        return result

    def Search_member_national(self, TableName, search):
        try:
            result = session.query(TableName).filter(TableName.nationalcode.like(f"%{search}%"))
            print(result)
            if result=="":
                return False
            else:
                return result

        except:
            return False




    def up_books(self , objold , objnew):
        objold.name_Book = objnew.name_Book
        objold.janr_Book = objnew.janr_Book
        objold.writer_Book = objnew.writer_Book
        objold.publisher_Book= objnew.publisher_Book
        objold.date_Book = objnew.date_Book
        objold.shabak_Book = objnew.shabak_Book
        objold.salon_book = objnew.salon_book
        objold.ghafase_book= objnew.ghafase_book
        objold.row_book = objnew.row_book
        session.commit()
        return True

    def up_member(self, objold, objnew):
        objold.name = objnew.name
        objold.family = objnew.family
        objold.nationalcode = objnew.nationalcode
        objold.phonenumber = objnew.phonenumber
        objold.homenumber = objnew.homenumber
        objold.addres = objnew.addres
        session.commit()
        return True

    def renewal_member(self, objold, objnew):
        objold.time_membership = objnew.time_membership
        session.commit()
        return True

    def renewal_book(self, objold, objnew):
        objold.return_date = objnew.return_date
        session.commit()
        return True

    def ReadByUsername(self, obj, username):
        return session.query(obj).filter(obj.username == username).first()

    def up_user(self, objold, objnew):
        objold.name = objnew.name
        objold.family = objnew.family
        objold.nationalcode = objnew.nationalcode
        objold.phonenumber = objnew.phonenumber
        objold.homenumber = objnew.homenumber
        objold.addres = objnew.addres
        objold.salary = objnew.salary
        session.commit()
        return True

    def up_userpass(self, objold, objnew):
        objold.username = objnew.username
        objold.password = objnew.password
        session.commit()
        return True

    def Search_user(self , TableName  , search):
        result = session.query(TableName).filter((TableName.name.like(f"%{search}%")) |
                                                 (TableName.family.like(f"%{search}%")) |
                                                 (TableName.nationalcode.like(f"%{search}%")) |
                                                 (TableName.phonenumber.like(f"%{search}%")) |
                                                 (TableName.homenumber.like(f"%{search}%")))

        return result













