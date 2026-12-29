from tkinter import *
from tkinter import ttk
from tkinter.scrolledtext import *
from tkinter.messagebox import *
from sqlite3 import *
from datetime import datetime
DB_NAME = "sms.db"

# data base setup
def db_setup():
	try :
		with connect(DB_NAME) as con :
			sql  = "create table if not exists students(id integer primary key autoincrement, first_name text , last_name text , class text ,id_no text UNIQUE , roll_no integer , contact integer, dob text , gender text , address text, UNIQUE(class , roll_no))"
			cursor = con.cursor()
			cursor.execute(sql)
			con.commit()
			print("done")
	except Exception as e:
		con.rollback()
		print("issue", e)

db_setup()




#save function to save the information
def save():

	first_name = ent_fn.get()
	if first_name == "":
		msg = "plz enter first name "
		lab_msg.configure(text=msg, fg = "red")
		ent_fn.focus()
		return

	last_name = ent_ln.get()
	if last_name == "":
		msg = "plz enter last name "
		lab_msg.configure(text=msg, fg = "red")
		ent_ln.focus()
		return

	class_name = ent_class.get()
	if class_name == "":
		msg = "plz enter class "
		lab_msg.configure(text=msg, fg = "red")
		ent_class.focus()
		return	

	id_no = ent_id.get()
	if id_no == "":
		msg = "plz enter id "
		lab_msg.configure(text=msg, fg = "red")
		ent_id.focus()
		return

	roll_no = ent_roll.get()
	if roll_no == "":
		msg = "plz enter roll no "
		lab_msg.configure(text=msg, fg = "red")
		ent_roll.focus()
		return

	contact = ent_contact.get()
	if contact == "":
		msg = "plz enter contact "
		lab_msg.configure(text=msg, fg = "red")
		ent_contact.focus()
		return

	dob = ent_dob.get()
	if dob == "":
		msg = "plz enter dob "
		lab_msg.configure(text=msg, fg = "red")
		ent_dob.focus()
		return
	try:
		date = datetime.strptime(dob, "%d/%m/%Y")
		msg="Valid DOB"
		lab_msg.configure(text=msg, fg = "green")

	except ValueError:
		msg="Invalid DOB"
		lab_msg.configure(text=msg, fg = "red")
		return

	gender = "Male" if c.get() == 1 else "Female"

	address = st_address.get(0.0, END).strip()
	if address == "":
		msg = "plz enter address "
		lab_msg.configure(text=msg, fg = "red")
		st_address.focus()
		return
	
	try :
		with connect (DB_NAME)as con :
			sql = "insert into students(first_name, last_name, class , id_no,roll_no, contact, dob, gender, address) values(?,?,?,?,?,?,?,?,?)"
			cursor = con.cursor()
			cursor.execute(sql,(first_name, last_name, class_name , id_no,roll_no, contact, dob, gender, address))
			con.commit()
			print("done")
			showinfo("success", "thank u for review")
			ent_fn.delete(0,END)
			ent_ln.delete(0,END)
			ent_class.delete(0,END)
			ent_id.delete(0,END)
			ent_roll.delete(0,END)
			ent_contact.delete(0,END)
			ent_dob.delete(0,END)
			st_address.delete(0.0, END)
			ent_fn.focus()

	except Exception as e:
		con.rollback()
		print("issue" , e )





#view function to view the infromation of stored student
def view_students():
    win = Toplevel(root)
    win.title("Student Records")
    win.geometry("1100x550+150+80")
    win.configure(bg="#f5f5f5")

    Label(
        win,
        text="Student Records",
        font=("Arial", 20, "bold"),
        bg="#f5f5f5",
        fg="#234"
    ).pack(pady=15)

    frame = Frame(win)
    frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

    columns = (
        "ID", "First Name", "Last Name", "Class",
        "ID No", "Roll No", "Contact", "DOB",
        "Gender", "Address"
    )

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=110, anchor="center")

    tree.column("ID", width=50)
    tree.column("Address", width=180)

    scroll_y = ttk.Scrollbar(
        frame,
        orient=VERTICAL,
        command=tree.yview
    )

    scroll_x = ttk.Scrollbar(
        frame,
        orient=HORIZONTAL,
        command=tree.xview
    )

    tree.configure(
        yscrollcommand=scroll_y.set,
        xscrollcommand=scroll_x.set
    )

    tree.grid(row=0, column=0, sticky="nsew")
    scroll_y.grid(row=0, column=1, sticky="ns")
    scroll_x.grid(row=1, column=0, sticky="ew")

    frame.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)

    try:
        with connect(DB_NAME) as con:
            cursor = con.cursor()
            cursor.execute("select * from students")
            data = cursor.fetchall()

            for d in data:
                tree.insert("", END, values=d)

    except Exception as e:
        showerror("Database Error", str(e))




#this is update function use to update student infromation
def update():
	try:
		with connect (DB_NAME)as con:
			sql = "update students set first_name=?, last_name=?, id_no=?,contact=?,dob=?, address=? where class =? AND roll_no=? "
			cursor = con.cursor()
			class_name = ent_class.get()
			roll_no = ent_roll.get()
			first_name = ent_fn.get()
			last_name = ent_ln.get()
			id_no = ent_id.get()
			contact = ent_contact.get()
			dob = ent_dob.get()
			address = st_address.get(0.0,END).strip()
			cursor.execute(sql,(first_name, last_name,id_no,contact,dob,address,class_name,roll_no))
			con.commit()
			if cursor.rowcount > 0:
				msg = "record updated "
				lab_msg.configure(text=msg, fg = "blue")
			else:
				msg = "student not found"
				lab_msg.configure(text=msg, fg = "red")
	except Exception as e :
		con.rollback()
		print("issue", e)
					
	

		


# MAIN WINDOW

root = Tk()
root.title("Student Management System")
root.geometry("1050x720+150+30")
root.resizable(False, False)
root.configure(bg="#f5f5f5")

# FONTS

title_font = ("Arial", 22, "bold")
label_font = ("Arial", 11)
entry_font = ("Arial", 12)


# HEADER

lab_header = Label(
    root,
    text="Student Management System",
    font=title_font,
    bg="#f5f5f5",
    fg="#234"
)
lab_header.pack(pady=20)


# FORM FRAME

form = LabelFrame(
    root,
    text="Student Details",
    font=("Arial", 13, "bold"),
    bg="white",
    padx=20,
    pady=15
)
form.pack(fill="both", expand=True, padx=35, pady=10)

for col in range(3):
    form.columnconfigure(col, weight=1)


# HELPER FUNCTIONS

def add_label(text, r, c):
    Label(
        form,
        text=text,
        font=label_font,
        bg="white"
    ).grid(
        row=r,
        column=c,
        sticky="w",
        padx=10,
        pady=(10, 5)
    )


def add_entry(r, c):
    ent = Entry(
        form,
        font=entry_font,
        width=25
    )
    ent.grid(
        row=r,
        column=c,
        sticky="ew",
        padx=10,
        pady=(0, 8),
        ipady=4
    )
    return ent


# FIRST ROW

add_label("First Name", 0, 0)
ent_fn = add_entry(1, 0)

add_label("Last Name", 0, 1)
ent_ln = add_entry(1, 1)

add_label("Class", 0, 2)
ent_class = add_entry(1, 2)


# SECOND ROW

add_label("Student ID", 2, 0)
ent_id = add_entry(3, 0)

add_label("Roll Number", 2, 1)
ent_roll = add_entry(3, 1)

add_label("Contact Number", 2, 2)
ent_contact = add_entry(3, 2)


# THIRD ROW

add_label("Date of Birth (DD/MM/YYYY)", 4, 0)
ent_dob = add_entry(5, 0)

add_label("Gender", 4, 1)

c = IntVar(value=1)

gender_frame = Frame(form, bg="white")
gender_frame.grid(row=5, column=1, sticky="w", padx=10)

Radiobutton(
    gender_frame,
    text="Male",
    variable=c,
    value=1,
    bg="white",
    font=entry_font
).pack(side=LEFT, padx=5)

Radiobutton(
    gender_frame,
    text="Female",
    variable=c,
    value=2,
    bg="white",
    font=entry_font
).pack(side=LEFT, padx=5)


# ADDRESS

add_label("Address", 6, 0)

st_address = ScrolledText(
    form,
    font=entry_font,
    width=50,
    height=4,
    wrap=WORD
)
st_address.grid(
    row=7,
    column=0,
    columnspan=3,
    sticky="ew",
    padx=10,
    pady=5
)


# MESSAGE

lab_msg = Label(
    form,
    text="",
    font=("Arial", 11),
    bg="white"
)
lab_msg.grid(
    row=8,
    column=0,
    columnspan=3,
    pady=10
)


# CLEAR FUNCTION

def clear_fields():
    ent_fn.delete(0, END)
    ent_ln.delete(0, END)
    ent_class.delete(0, END)
    ent_id.delete(0, END)
    ent_roll.delete(0, END)
    ent_contact.delete(0, END)
    ent_dob.delete(0, END)

    st_address.delete("1.0", END)

    c.set(1)
    lab_msg.configure(text="")

    ent_fn.focus()


# BUTTONS

button_frame = Frame(form, bg="white")
button_frame.grid(
    row=9,
    column=0,
    columnspan=3,
    pady=20
)

Button(
    button_frame,
    text="Save Student",
    font=("Arial", 11),
    width=15,
    command=save,
    bg="#2878B5",
    fg="white"
).pack(side=LEFT, padx=8)

Button(
    button_frame,
    text="View Records",
    font=("Arial", 11),
    width=15,
    command=view_students
).pack(side=LEFT, padx=8)

Button(
    button_frame,
    text="Update Student",
    font=("Arial", 11),
    width=15,
    command=update,
    bg="#16803C",
    fg="white"
).pack(side=LEFT, padx=8)

Button(
    button_frame,
    text="Clear Fields",
    font=("Arial", 11),
    width=15,
    command=clear_fields
).pack(side=LEFT, padx=8)


root.mainloop()