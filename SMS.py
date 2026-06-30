import mysql.connector as mysql
from tkinter import ttk
import tkinter
import tkinter.messagebox
window = tkinter.Tk()
window.title("STUDENT MANAGEMENT SYSTEM")
window.geometry("700x600")
window.configure(bg='lightgreen')

conn = mysql.connect(user="root",password="123456",host="127.0.0.1",port="3306",db="student")

cursor = conn.cursor()

v1 = tkinter.StringVar()
v2 = tkinter.StringVar()
v3 = tkinter.StringVar()

def clear():
    v1.set("")
    v2.set("")
    v3.set("")

def save():
    sid = v1.get()
    sname = v2.get()
    smarks = v3.get()
    
    if not sid or not sname or not smarks:
        tkinter.messagebox.showwarning('Warning',"Fill all fields!")
        return
    
    #convert string to float
    smarks = float(smarks)

    
    if smarks >= 90:
        sgrade='O'
    elif smarks >= 80:
        sgrade='A+'
    elif smarks >= 70:
        sgrade='A'
    elif smarks >= 60:
        sgrade='B+'
    elif smarks >= 55:
        sgrade='B'
    elif smarks >= 50:
        sgrade='C'
    elif smarks >= 40:
        sgrade='P'
    else:
        sgrade='F'
    
    
    sql = "INSERT INTO stu VALUES({},'{}',{},'{}');".format(sid,sname,smarks,sgrade)

    try:
        cursor.execute(sql)
        m = tkinter.messagebox.showinfo("Save","Record Saved Successfully")
    except mysql.Error as err:
        print(err)

    conn.commit()
    clear()
    

def search():

    if v1.get()=='':
        tkinter.messagebox.showwarning("Warning","Please enter Student ID")
    else:
        sql = "SELECT * FROM stu WHERE sid={};".format(v1.get())

        try:
            cursor.execute(sql)
            row = cursor.fetchone()
            if row == None:
                m = tkinter.messagebox.showinfo("Student","No Record Found")
                clear()
            else:
                v2.set(row[1])
                v3.set(row[2])
        except mysql.Error as err:
            print(err)

def update():
    sid = v1.get()
    sname = v2.get()
    smarks = v3.get()

    if not sid or not sname or not smarks:
        m= tkinter.messagebox.showwarning("Warning","Fill All Fields!")
    else:
        ans = tkinter.messagebox.askyesno("Update","Do you want to save the changes ?")

        if ans:
            smarks = float(smarks)
            if smarks >= 90:
                sgrade='O'
            elif smarks >= 80:
                sgrade='A+'
            elif smarks >= 70:
                sgrade='A'
            elif smarks >= 60:
                sgrade='B+'
            elif smarks >= 55:
                sgrade='B'
            elif smarks >= 50:
                sgrade='C'
            elif smarks >= 40:
                sgrade='P'
            else:
                sgrade='F'

            sql = "UPDATE stu SET sname='{}',smarks={},sgrade='{}' WHERE sid={};".format(sname,smarks,sgrade,sid)

            try:
                cursor.execute(sql)
                m= tkinter.messagebox.showinfo("Update","Data Updated Successfully")
            except mysql.Error as err:
                print(err)
    conn.commit()
    clear()

def delete():
    if v1.get()=='':
        m = tkinter.messagebox.showerror('Student',"Please enter student ID")
    else:
        try:
            sql="DELETE FROM stu WHERE sid={};".format(v1.get())
            ans = tkinter.messagebox.askyesno('Delete','Are you confirm to delete this record')
            if ans:
                cursor.execute(sql)
                m = tkinter.messagebox.showinfo('Delete',"Record deleted successfully")
        except mysql.Error as err:
            print(err)
    conn.commit()
    clear()

def on_select(event):
    selected = tree.selection()
    if selected:
        item = tree.item(selected[0])
        values = item['values']
        v1.set(values[0])
        v2.set(values[1])
        v3.set(values[2])

def all_Record():
    # Clear existing items
    for item in tree.get_children():
        tree.delete(item)
    
    # Fetch all records
    cursor.execute("SELECT * FROM stu ORDER BY sid")
    records = cursor.fetchall()
    
    # Insert into treeview
    for record in records:
        tree.insert('', 'end', values=record)


l1 = tkinter.Label(window,text="Student ID: ").grid(row=1,column=1,sticky='w',padx=20,pady=5)
l2 = tkinter.Label(window,text="Student Name: ").grid(row=2,column=1,sticky='w',padx=20,pady=5)
l3 = tkinter.Label(window,text="Student Marks: ").grid(row=3,column=1,sticky='w',padx=20,pady=5)

sid = tkinter.Entry(window,width=5,textvariable=v1).grid(row=1,column=2,sticky='w',padx=20,pady=5)
sname = tkinter.Entry(window,width=25,textvariable=v2).grid(row=2,column=2,sticky='w',padx=20,pady=5)
smarks = tkinter.Entry(window,width=25,textvariable=v3).grid(row=3,column=2,sticky='w',padx=20,pady=5)

table_frame = tkinter.LabelFrame(window, text="Student Records", font=("Arial", 10, "bold"))
table_frame.grid(row=6, column=1, columnspan=4, padx=10, pady=10, sticky='nsew')

columns = ('sid', 'sname', 'smarks', 'sgrade')
tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=8)

tree.heading('sid', text='ID')
tree.heading('sname', text='Name')
tree.heading('smarks', text='Marks')
tree.heading('sgrade', text='Grade')

tree.column('sid', width=60, anchor='center')
tree.column('sname', width=150)
tree.column('smarks', width=80, anchor='center')
tree.column('sgrade', width=60, anchor='center')

scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side='left', fill='both', expand=True)
scrollbar.pack(side='right', fill='y')

tree.bind('<<TreeviewSelect>>', on_select)

button_frame = tkinter.Frame(window, bg='lightgreen')
button_frame.grid(row=4, column=1, columnspan=2, pady=10)

tkinter.Button(button_frame, text='Save', command=save, bg='#27ae60', fg='white').pack(side='left', padx=5)
tkinter.Button(button_frame, text='Search', command=search, bg='#3498db', fg='white').pack(side='left', padx=5)
tkinter.Button(button_frame, text='Update', command=update, bg='#f39c12', fg='white').pack(side='left', padx=5)
tkinter.Button(button_frame, text='Delete', command=delete, bg='#e74c3c', fg='white').pack(side='left', padx=5)
tkinter.Button(button_frame, text='Clear', command=clear, bg='#95a5a6', fg='white').pack(side='left', padx=5)
tkinter.Button(button_frame, text='All Records', command=all_Record, bg='#27ae60', fg='white').pack(side='left', padx=5)

window.mainloop()
conn.close()