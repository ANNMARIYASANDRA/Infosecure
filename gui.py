from tkinter import *
from tkinter import messagebox
import os
import binascii
from Bio.Seq import Seq
import timeit
from PIL import ImageTk, Image
from tkinter.filedialog import askopenfilename
from tkinter import messagebox
from tkinter import ttk

from sec_enhance import *
from dna_mapping import *
from apply_aes import *


_root_window = Tk()


_root_window.title("Infosecure")
_root_window.geometry("1300x500")


_root_window.minsize(1300,650)
_root_window.maxsize(1300,650)





def Dec(field_char):
    normal_key=field_char.get()

    dna_encrypted_key=dna_encrypt(normal_key)

    print("\nDNA Encrypted Key : ",dna_encrypted_key)
    aes_key = dna_encrypted_key.encode()

    decrypted_text = aes_decrypt(aes_key, encrypted_text_[:encrypted_text_length])

    print("Decrypted text : ",decrypted_text)

    # Step 6: Extract secret data using steganography
    extracted_secret_data = extract_secret_data(encrypted_text_, encrypted_text_length)

    print("Extracted Secret Data:", extracted_secret_data)

    # Step 7: Reverse Differential Privacy
    original_plaintext = reverse_obfuscation(decrypted_text)

    print("\nOrginial Text:", original_plaintext)
    text2.delete(1.0, END)  
    text2.insert(END, original_plaintext)

    text3.delete(1.0, END)  
    text3.insert(END, extracted_secret_data)

    messagebox.showinfo("Success", "Decryption successful!")





def Enc(t_area1,field_char,newfield_char):
    try:

        normal_key=field_char.get()
        plaintext=t_area1.get("1.0",'end')
        secret_msg=newfield_char.get()

        print("\nKey : ",normal_key)
        print("\nPlainText : ",plaintext)
        print("\nSecret Message : ",secret_msg)

        listbox.insert(END, "Loading PlainText...")
        listbox.insert(END, plaintext)
        listbox.insert(END, "Loading Key...")
        listbox.insert(END, normal_key)
        listbox.insert(END, "Loading Secret Message...")
        listbox.insert(END, secret_msg)

        obfuscated_plaintext = apply_dp(plaintext)
        print("\nAfter Differential Privacy: ", obfuscated_plaintext)

        listbox.insert(END, "Applying Differential Privacy...")
        listbox.insert(END, obfuscated_plaintext)

        dna_encrypted_key = dna_encrypt(normal_key)
        print("\nDNA Encrypted Key :",dna_encrypted_key)

        
        
        listbox.insert(END, "Perform DNA Encryption on Key...")
        listbox.insert(END, dna_encrypted_key)


        aes_key = dna_encrypted_key.encode()
        encrypted_text = aes_encrypt(aes_key, obfuscated_plaintext)

        # Step 4: Embed secret data using steganography
        global encrypted_text_,encrypted_text_length
        encrypted_text_ = embed_secret_data(encrypted_text, secret_msg)
        print("\nEncrypted Text",encrypted_text)
        print("----------------------------------")
        
        listbox.insert(END, "After Encryption and Steganography")
        listbox.insert(END, encrypted_text)

        print("----------------------------------")

        encrypted_text_length = len(encrypted_text)
        print("\nEncrypted Text Length : ",encrypted_text_length)
        listbox.insert(END, "Length of Encrypted Text")
        listbox.insert(END, encrypted_text_length)

        messagebox.showinfo("Success", "Encrypted successful!")

        field_char.set("")  # Clear entry field value
        t_area1.delete("1.0", END)  # Clear text field value
        newfield_char.set("")

    except:
        messagebox.showerror("Error", "Provide Key with correct length!")


def Go_to_home():
    global _s_new_frame
    _s_new_frame.pack_forget()
    _s_new_frame = Frame(_root_window, bg="salmon")
    _s_new_frame.pack(side="top", fill="both", expand=True)
    initial_pic = Image.open("Extras/home.jpg")
    initial_image = ImageTk.PhotoImage(initial_pic.resize((1300,650), Image.ANTIALIAS))
    start_lb = Label(_s_new_frame, image=initial_image)
    start_lb.image = initial_image
    start_lb.pack()


    # Create a themed style for a modern look
    style = ttk.Style()
    style.configure('Title.TLabel', font=('Arial', 26, 'bold'), background='white')

    # Create the label with the themed style
    tit_le = ttk.Label(_root_window, text="Welcome to Infosecure", style='Title.TLabel')
    tit_le.place(x=450, y=300)


 
def Test_Page():
    global _s_new_frame
    _s_new_frame.pack_forget()

    _s_new_frame = Frame(_root_window, bg="white")
    _s_new_frame.pack(side="top", fill="both", expand=True)

    global s1_frame
    s1_frame = Frame(_s_new_frame, bg="#AFE1AF")
    s1_frame.place(x=0, y=0, width=650, height=650)
    s1_frame.config()

    s2_title = Label(s1_frame, text="Encryption", font="arial 16 bold", bg="#AFE1AF")
    s2_title.pack(padx=0, pady=10)

    s2_title_ = Label(s1_frame, text="Key :",
                   font="arial 12 bold", bg="#AFE1AF")
    s2_title_.place(x=100, y=50)
    s21_title_ = Label(s1_frame, text="Secret Message :",
                   font="arial 12 bold", bg="#AFE1AF")
    s21_title_.place(x=350, y=50)
    my_label = Label(s1_frame, text="Plain Text:", font="arial 12 bold", bg="#AFE1AF")
    my_label.place(x=100, y=120)
    
   
    global field_char,input_filed1,newfield_char,listbox
    field_char=StringVar()
    newfield_char=StringVar()
    t_area1=Text(s1_frame,height=6,width=54)
    t_area1.place(x=100,y=150)
    input_filed1 = Entry(s1_frame, textvariable=field_char, bd=2, width=30)
    input_filed1.place(x=100, y=80)

    input_filed2 = Entry(s1_frame, textvariable=newfield_char, bd=2, width=30)
    input_filed2.place(x=350, y=80)
 
    btn_up = Button(
        s1_frame, text="Encrypt",width=20,height=2, command=lambda: Enc(t_area1,field_char,newfield_char), bg="gold3")
    btn_up.place(x=250,y=280)


    process_label = Label(s1_frame, text="Process:", font="arial 12 bold", bg="#AFE1AF")
    process_label.place(x=100, y=340)

    listbox = Listbox(s1_frame, height=12, width=70)
    listbox.place(x=100, y=380) 



    #########################################

    global widget_frame
    widget_frame = Frame(_s_new_frame, bg="#C9CC3F")
    widget_frame.place(x=650, y=0, width=650, height=650)
    widget_frame.config()

    s2_title = Label(widget_frame, text="Decryption", font="arial 16 bold", bg="#C9CC3F")
    s2_title.pack(padx=0, pady=10)

    s2_title_ = Label(widget_frame, text="Key :",
                   font="arial 12 bold", bg="#C9CC3F")
    s2_title_.place(x=140, y=150)

    my_label = Label(widget_frame, text="Decrypted Data:", font="arial 12 bold", bg="#C9CC3F")
    my_label.place(x=140, y=230)
   

    global field_char1,text2,text3
    field_char1=StringVar()


    input_filed1 = Entry(widget_frame, textvariable=field_char1, bd=2, width=30)
    input_filed1.place(x=200, y=150)

    text2=Text(widget_frame,height=6,width=50)
    text2.place(x=140,y=270)

    my_label_ = Label(widget_frame, text="Secret Message:", font="arial 12 bold", bg="#C9CC3F")
    my_label_.place(x=140, y=400)

    text3=Text(widget_frame,height=1,width=30)
    text3.place(x=140,y=430)
 

    btn_up = Button(
        widget_frame, text="Decrypt",width=20,height=2, command=lambda: Dec(field_char1), bg="SeaGreen3")
    btn_up.place(x=460,y=140)
  

_s_new_frame = Frame(_root_window, bg="salmon")
_s_new_frame.pack(side="top", fill="both", expand=True)
initial_pic = Image.open("Extras/home.jpg")
initial_image = ImageTk.PhotoImage(initial_pic.resize((1300,650), Image.ANTIALIAS))
start_lb = Label(_s_new_frame, image=initial_image)
start_lb.image = initial_image
start_lb.pack()

# Create a themed style for a modern look
style = ttk.Style()
style.configure('Title.TLabel', font=('Arial', 26, 'bold'), background='white')

# Create the label with the themed style
tit_le = ttk.Label(_root_window, text="Welcome to Infosecure", style='Title.TLabel')
tit_le.place(x=450, y=300)

my_menu = Menu(_root_window)
checkmenu = Menu(my_menu)
my_menu.add_command(label="Homepage", command=Go_to_home)
my_menu.add_command(label="Check", command=Test_Page)
_root_window.config(menu=my_menu)
_root_window.mainloop()
