from sqlalchemy import   Column , Integer , String ,TEXT , create_engine ,NVARCHAR , VARCHAR ,DateTime
from sqlalchemy.orm import declarative_base
from features import store
from pyodbc import *
from jdatetime import datetime

engine=create_engine(store.store["connecton"])
Base=declarative_base()


class Books (Base):
    __tablename__ = "Books"
    id = Column(Integer , primary_key=True)
    name_Book = Column(NVARCHAR)
    janr_Book = Column(NVARCHAR)
    writer_Book = Column(NVARCHAR)
    publisher_Book = Column(NVARCHAR)
    date_Book = Column(VARCHAR)
    shabak_Book = Column(VARCHAR)
    salon_book = Column(NVARCHAR)
    ghafase_book = Column(VARCHAR)
    row_book = Column(VARCHAR)

    def __init__(self , name_Book , janr_Book , writer_Book , publisher_Book , date_Book , shabak_Book , salon_book , ghafase_book , row_book):

        self.name_Book=name_Book
        self.janr_Book=janr_Book
        self.writer_Book=writer_Book
        self.publisher_Book=publisher_Book
        self.date_Book=date_Book
        self.shabak_Book=shabak_Book
        self.salon_book=salon_book
        self.ghafase_book=ghafase_book
        self.row_book=row_book

class Membership (Base):
    __tablename__ = "Membership"
    id = Column(Integer , primary_key=True)
    name = Column(NVARCHAR)
    family = Column(NVARCHAR)
    nationalcode = Column(NVARCHAR)
    phonenumber = Column(NVARCHAR)
    homenumber = Column(VARCHAR)
    addres = Column(NVARCHAR)
    time_membership = Column(DateTime, nullable=True)


    def __init__(self , name , family , nationalcode , phonenumber , homenumber , addres , time_membership):

        self.name=name
        self.family=family
        self.nationalcode=nationalcode
        self.phonenumber=phonenumber
        self.homenumber=homenumber
        self.addres=addres
        self.time_membership=time_membership

class Book_loan(Base):
    __tablename__ = "Book_loan"
    id=Column(Integer , primary_key=True)
    Book_name=Column(NVARCHAR)
    Member_name=Column(NVARCHAR)
    get_date=Column(DateTime)
    return_date=Column(DateTime)

    def __init__(self , Book_name , Member_name , get_date , return_date) :
        self.Book_name=Book_name
        self.Member_name=Member_name
        self.get_date=get_date
        self.return_date=return_date


class User (Base):
    __tablename__ = "User"
    id=Column(Integer , primary_key=True)
    name=Column(NVARCHAR)
    family=Column(NVARCHAR)
    username=Column(VARCHAR)
    password=Column(String)
    role=Column(Integer)

    def __init__(self , name="" , family="" , username="" , password="" , role=3):
        self.name=name
        self.family=family
        self.username=username
        self.password=password
        self.role=role

class Users (Base):
    __tablename__ = "Users"
    id = Column(Integer , primary_key=True)
    name = Column(NVARCHAR)
    family = Column(NVARCHAR)
    nationalcode = Column(NVARCHAR)
    phonenumber = Column(NVARCHAR)
    homenumber = Column(VARCHAR)
    addres = Column(NVARCHAR)
    salary = Column(NVARCHAR)



    def __init__(self , name , family , nationalcode , phonenumber , homenumber , addres , salary):

        self.name=name
        self.family=family
        self.nationalcode=nationalcode
        self.phonenumber=phonenumber
        self.homenumber=homenumber
        self.addres=addres
        self.salary=salary



Base.metadata.create_all(engine)



