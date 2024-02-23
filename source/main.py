import tkinter as tk
from tkinter import Tk, Frame, Label, Entry, Button, messagebox, ttk
import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
#from PIL import Image, ImageTk
from tkinter import Label, PhotoImage, Button, Canvas


conn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Asri@21',

)
cursor = conn.cursor()
cursor.execute('create database if not exists LOVELYHABITAT')

cursor.execute('use LOVELYHABITAT')


#from PIL import Image, ImageTk
fonts = ('Times Of New Roman', 12, 'bold')
user = 'Krishna'
passw = '1234'



class Login:
    def __init__(self, root):
        self.root = root
       

        self.loginn_frame = Frame(self.root, width = 2000, height = 2000, bg = '#404040')
        self.loginn_frame.place(x = 0, y = 0)
        

        self.login_frame = Frame(self.root, width = 1400, height = 650, bg = '#e6e6fa')
        self.login_frame.place(x = 70, y = 70)

        self.img = PhotoImage(file='hellooo.png')
        self.label_image = Label(self.login_frame, image=self.img, border=5, bg='white')
        self.label_image.place(x=2, y=12)

        # self.bg = Image.open('..//assets//hellooo.png')
        # self.bg = ImageTk.PhotoImage(self.bg)
        # self.lbl = Label(self.login_frame, image = self.bg, width = 250)
        # self.lbl.pack()
        # self.lbl.place(x = 13, y = 18)
        self.login_frame_acc = Frame(self.root, width = 400, height = 500, bg = '#9c9cb5')
        self.login_frame_acc.place(x = 1000, y = 150)

        self.user_name = Label(self.login_frame_acc, text = 'NAME', font = fonts, bg = '#9c9cb5', fg = 'black', width = 10)
        self.user_name.place(x = 5, y = 25)
        self.user_name_entry = Entry(self.login_frame_acc, width  = 17, font = fonts, bg = '#dbbfd8')
        self.user_name_entry.place(x = 35, y = 55)

        self.user_pass = Label(self.login_frame_acc, text = 'PASSWORD', font = fonts, bg = '#9c9cb5', fg = 'black', width = 10)
        self.user_pass.place(x = 30, y = 90)
        self.user_pass_entry = Entry(self.login_frame_acc, width  = 17, font = fonts, bg = '#dbbfd8', show = "*")
        self.user_pass_entry.place(x = 35, y = 125)

        self.submit_btn = Button(self.login_frame_acc, text = 'LOGIN', bg = '#404040', fg = 'white', font = fonts, command = self.check_login, cursor = 'hand2', activebackground = 'blue')
        self.submit_btn.place(x = 83, y = 190)

        self.submit_btn = Button(self.login_frame_acc, text = 'SIGN_UP', bg = '#404040', fg = 'white', font = fonts, command = self.acnt_signup, cursor = 'hand2', activebackground = 'blue')
        self.submit_btn.place(x = 80, y = 240)

    def acnt_signup(self):

        self.login_frame_acc.destroy()
        self.signup_frame = Frame(self.root, width = 340, height = 300, bg = '#9c9cb5')
        self.signup_frame.place(x = 110, y = 30)

        self.set_user_name = Label(self.signup_frame, text = 'USERNAME', font = fonts, fg = 'black', bg = '#9c9cb5', width = 10)
        self.set_user_name.place(x = 5, y = 35)
        self.set_user_name_entry = Entry(self.signup_frame, width  = 15, font = fonts, bg = '#dbbfd8')
        self.set_user_name_entry.place(x = 190, y = 35)

        self.set_mobile = Label(self.signup_frame, text = 'MOBILE NO.', font = fonts, fg = 'black', bg = '#9c9cb5', width = 10)
        self.set_mobile.place(x = 4, y = 75)
        self.set_mobile_entry= Entry(self.signup_frame, width  = 15, font = fonts, bg = '#dbbfd8')
        self.set_mobile_entry.place(x = 190, y = 75)

        self.set_mail = Label(self.signup_frame, text = 'EMAIL', font = fonts, fg = 'black', bg = '#9c9cb5', width = 5)
        self.set_mail.place(x = 5, y = 115)
        self.set_mail_entry = Entry(self.signup_frame, width  = 15, font = fonts, bg = '#dbbfd8')
        self.set_mail_entry.place(x = 190, y = 115)

        self.set_pass = Label(self.signup_frame, text = 'PASSWORD', font = fonts, fg = 'black', bg = '#9c9cb5', width = 10)
        self.set_pass.place(x = 5, y = 155)
        self.set_pass_entry = Entry(self.signup_frame, width  = 15, font = fonts, bg = '#dbbfd8')
        self.set_pass_entry.place(x = 190, y = 155)

        self.set_pass_cnf = Label(self.signup_frame, text = 'CONFIRM PASSWORD', font = fonts, fg = 'black', bg = '#9c9cb5', width = 18)
        self.set_pass_cnf.place(x = 1, y = 195)
        self.set_pass_entry_cnf = Entry(self.signup_frame, width  = 15, font = fonts, bg = '#dbbfd8')
        self.set_pass_entry_cnf.place(x = 190, y = 195)

        

        self.submit_btn = Button(self.signup_frame, text = 'SUBMIT', bg = '#404040', fg = 'white', font = fonts, cursor = 'hand2', activebackground = 'blue', command =self.save_data)
        self.submit_btn.place(x = 130, y = 250)

    def save_data(self)-> None:
        self.uname = self.set_user_name_entry.get()
        self.mbno =  self.set_mobile_entry.get()
        self.umail = self.set_mail_entry.get()
        self.upass = self.set_pass_entry.get()
        self.ucpass = self.set_pass_entry_cnf.get()

        cursor.execute(f"SELECT * FROM user_details WHERE username = '{self.uname}'")
        self.data = cursor.fetchall()
        self.data = [data[0] for data in self.data]

        if self.upass == self.ucpass and len(self.data) == 0:
            self.query = f"insert into user_details values('{self.uname}',{self.mbno},'{self.umail}','{self.upass}')"
            cursor.execute(self.query)
            conn.commit()
            messagebox.showinfo('SAVED','SUCCESSFULLY SIGNED UP')

            self.signup_frame.destroy()
            dashboard = Dashboard(self.root)
        elif len(self.data) != 0:
            messagebox.showinfo('error','username already exists')
        elif self.upass != self.ucpass:
            messagebox.showinfo('error','password reentered is not same as pass')




    def disp_data(self):
        self.root = root
        self.disp_frame = Frame(self.root, bg = 'white', width= 549, height= 349, bd = 2 , relief= 'ridge')
        self.disp_frame.place(x = 0, y = 0)

        cursor.execute('select * from user_details where username = "Abhi" ')
        self.data = cursor.fetchall()
        self.data = [data[0] for data in self.data]

        print(self.data)


        

    def check_login(self):
        self.name = self.user_name_entry.get()
        self.password = self.user_pass_entry.get()

        cursor.execute(f"SELECT * FROM user_details WHERE username = '{self.name}'")
        self.data = cursor.fetchall()
        self.data = [data[0] for data in self.data]
        self.fdata = ''.join(self.data)

        print(self.data)
        
        cursor.execute(f"SELECT * FROM user_details WHERE username = '{self.name}'")
        self.pass_data = cursor.fetchall()
        self.pass_data = [data[3] for data in self.pass_data]
        self.fpass_data = ''.join(self.pass_data)

        print(self.pass_data)
        




        if self.name == self.fdata:
            if self.password == self.fpass_data:
                messagebox.showinfo('WELCOME','WELCOME TO PET WORLD')
                self.login_frame_acc.destroy()
                dashboard = Dashboard(self.root)
            else:
                messagebox.showerror('WRONG PASSWORD','CHECK YOUR PASSWORD')
        else:
            messagebox.showerror('WRONG ID','INVALID USERNAME')
        
class Dashboard:
    def __init__(self, root):
        #self.root = loginn_frame
        self.root = root
       


        self.login1 = Frame(self.root, width = 2000, height = 2000, bg = 'light green')
        self.login1.place(x = 0, y = 0)

        self.logout_btn = Button(self.login1, text = 'LOGOUT', bg = '#404040', fg = 'white', font = fonts, command = self.visit_again, cursor = 'hand2', activebackground = 'blue')
        self.logout_btn.place(x = 1800, y = 10)


        self.root.title('WELCOME TO THE PET FAMILY')
        #self.d_frame = root
        #self.d_frame.place(x = 0, y = 0)
        
        user_name1 = Label(self.root, text = 'Do not pity a shelter dog. Adopt one', font = ("patrick", 15), bg = '#404040', fg = '#e6e6fa', width = 150, height=8)
        user_name1.place(x = 0, y = 0)

        user_name2 = Label(self.root, text = '', font = fonts, bg = '#404040', fg = '#e6e6fa', width = 20, height=150)
        user_name2.place(x = 0, y = 10)

        btn = Button(self.root, text = 'HOME', bg = '#404040',relief=tk.FLAT, fg = '#e6e6fa', font = fonts, cursor = 'hand2',command=self.funhomepage, activebackground = 'green',width=19) 
        btn.place(x = 0, y=280)

        # Set the position of button on the top of window.   
        #btn.pack(side = 'top')
        btn1 = Button(self.root, text = 'BUYER', bg = '#404040',relief=tk.FLAT, fg = '#e6e6fa', font = fonts, cursor = 'hand2',command = self.buyerclass, activebackground = 'green',width=19) 
        btn1.place(x = 0, y=380)

        btn2 = Button(self.root, text = 'SELLER', bg = '#404040', relief=tk.FLAT,fg = '#e6e6fa', font = fonts, command=self.sellerclass, cursor = 'hand2', activebackground = 'green',width=19) 
        btn2.place(x = 0, y=480)

        btn3 = Button(self.root, text = 'ABOUT CARE', bg = '#404040', relief=tk.FLAT,fg = '#e6e6fa', font = fonts, command=self.careclass , cursor = 'hand2', activebackground = 'green',width=19) 
        btn3.place(x = 0, y=580)

        btn4 = Button(self.root, text = 'ABOUT FEEDING', bg = '#404040',relief=tk.FLAT, fg = '#e6e6fa', font = fonts, cursor = 'hand2', activebackground = 'green',width=19) 
        btn4.place(x = 0, y=680)
        
        self.login2 = Frame(self.root, width = 2000, height = 2000, bg = '#9c9cb5')
        self.login2.place(x = 205, y = 100)

        self.img1 = PhotoImage(file='mainpup.png')
        self.label_image1 = Label(self.login2, image=self.img1, bg = "#9c9cb5",border=0,width=750,height=500)
        self.label_image1.place(x=300, y=50)

    def sellerclass(self):

        self.login2.destroy()

        self.login9 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login9.place(x = 205, y = 100)

        self.label = Label(self.login9, text="Select an image:")
        self.label.place(x = 600, y = 100)

        self.select_button = Button(self.login9, text="Select Image", command=self.select_image)
        self.select_button.place(x = 600, y = 250)

        self.save_button = Button(self.login9, text="Save Image", command=self.save_image)
        self.save_button.place(x = 600, y = 400)
    
    def insert_image_into_database(self, image_data):
        try:
            # SQL query to insert image data into database
            sql = "INSERT INTO images (image_data) VALUES (%s)"
            self.cursor.execute(sql, (image_data,))
            self.db.commit()
            print("Image saved to database successfully")
        except Exception as e:
            print("Error occurred while saving image:", e)
    

    def select_image(self):
        file_path = filedialog.askopenfilename(title="Select an image file", filetypes=[("Image files", ".png;.jpg;*.jpeg")])
        if file_path:
            self.display_selected_image(file_path)

    def display_selected_image(self, file_path):
        image = Image.open(file_path)
        image = image.resize((200, 200))  # Resize the image for 
        
        self.img = PhotoImage(file='')
        self.label_image = Label(self.login9, image=self.img, border=5, bg='white')
        self.label_image.place(x=2, y=12)




        photo = ImageTk.PhotoImage(image)

        self.label.config(image=photo)
        self.label.image = photo
        self.selected_image_path = file_path


    def save_image(self):
        if hasattr(self, 'selected_image_path'):
            with open(self.selected_image_path, 'rb') as image_file:
                image_data = image_file.read()

            image_name = self.selected_image_path.split('/')[-1]  # Extract the image name
            self.insert_image_into_database(image_data)

        try:
            # Using parameterized query to insert image data
            query = "INSERT INTO images (name, image) VALUES (%s, %s)"
            cursor.execute(query, (image_name, image_data))
            conn.commit()
            print("Image saved to the database.")

            cursor.execute("SELECT name, image FROM images")
            self.images = cursor.fetchall()
            self.current_image_index = 0

            if self.images:
                self.ImagedisplayApp()
        
        except mysql.connector.Error as e:
            print(f"Error: {e}") 


    def visit_again(self):
        self.login1.destroy()

        self.visitagain = Frame(self.root, width = 2000, height = 2000, bg = '#9c9cb5')
        self.visitagain.place(x = 0, y = 0)

        self.logoff = Label(self.visitagain, text = 'Logging off, but not saying goodbye! Your next visit to our furry friends is just a click away. Until then, may your day be as joyful as a puppy’s tail wag.', font = ("patrick", 15), bg = '#404040', fg = '#e6e6fa', width = 150, height=8)
        self.logoff.place(x = 0, y = 0)


        



    def funhomepage(self):
        self.login4.destroy()
        self.login5.destroy()
        self.login6.destroy()
        self.login7.destroy()
        self.login8.destroy()


        self.login2 = Frame(self.root, width = 2000, height = 2000, bg = '#9c9cb5')
        self.login2.place(x = 205, y = 100)

        self.img1 = PhotoImage(file='mainpup.png')
        self.label_image1 = Label(self.login2, image=self.img1, bg = "#9c9cb5",border=0,width=750,height=500)
        self.label_image1.place(x=300, y=50)


        #def on_select(event):
        #    selected_item = combo.get()
        #    print(f"Selected: {selected_item}")
        # root=Tk()
        # dog=PhotoImage(file='C:\\Users\\Asritha Naramsetti\\Downloads\\adopt-png.png')
        # label=ttk.Label(root,image=dog)
        # label.place(x=0,y=0)
        # PhotoImage(file='C:\\Users\\Asritha Naramsetti\\Downloads\\adopt-png.png')

        root.title("Adopt pets don't shop")
    def buyerclass(self):
        pass
    def careclass(self):
        self.login2.destroy()

        self.login4 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login4.place(x = 205, y = 100)
        self.image = PhotoImage(file='findog.png')
        self.image_button = Button(root, image=self.image, command=self.careclassactiondog, border=0, bg='#e6e6fa', width=200, height=200)
        self.image_button.place(x = 350, y=400)

        self.image1 = PhotoImage(file='fcat.png')
        self.image_button1 = Button(root, image=self.image1, command=self.careclassactioncat, border=0, bg='#e6e6fa', width=200, height=200)
        self.image_button1.place(x = 650, y=400)

        self.image2 = PhotoImage(file='fbird.png')
        self.image_button2 = Button(root, image=self.image2, command=self.careclassactionbird, border=0, bg='#e6e6fa', width=200, height=200)
        self.image_button2.place(x = 950, y=400)

        self.image3 = PhotoImage(file='frabbit.png')
        self.image_button3 = Button(root, image=self.image3, command=self.careclassactionrabbit, border=0, bg='#e6e6fa', width=200, height=200)
        self.image_button3.place(x = 1250, y=370)



# Place the button on the window
        # image_button.pack()
    def careclassactiondog(self):
        self.login4.destroy()

        self.login5 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login5.place(x = 205, y = 100)

    def careclassactioncat(self):
        self.login4.destroy()

        self.login6 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login6.place(x = 205, y = 100)
    
    def careclassactionbird(self):
        self.login4.destroy()

        self.login7 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login7.place(x = 205, y = 100)

    def careclassactionrabbit(self):
        self.login4.destroy()

        self.login8 = Frame(self.root, width = 2000, height = 2000, bg = '#e6e6fa')
        self.login8.place(x = 205, y = 100)
        
root = Tk()
root.title('LOVELY HABITAT')
root.geometry('550x350+550+200')
root.resizable(True, True)
login = Login(root)
root.mainloop()