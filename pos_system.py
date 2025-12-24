import tkinter as tk
import pymysql
from tkinter import ttk
from tkinter import messagebox

class pos():
  def __init__(self, root):
    self.root = root
    self.root.title("Super Market")
    self.root.geometry("1540x800+0+0")

    mainTitle = tk.Label(self.root, text = "Super Market POS System", bg = "light gray", fg = "red", bd = 5, relief = "groove", font = ("Ariel", 40, "bold"))
    mainTitle.pack(side = "top", fill = "x")

    # ========Variables=======

    self.item_name = tk.StringVar()
    self.item_price = tk.IntVar()
    self.item_quant = tk.IntVar()
    self.total = tk.IntVar()

    # ++++++++++ INPUT FRAME  +++++++++

    self.inputFrame = tk.Frame(self.root, bg = "light gray", bd = 5, relief = "groove")
    self.inputFrame.place(x=10, y = 90, width= 400, height=550)


# ====================Lable================


    item = tk.Label(self.inputFrame, text = "Item Name : ", bg = "light gray", font = ("Ariel", 15, "bold"))
    item.grid(row = 0, column=0, padx = 10, pady=30)
    self.itemIn = ttk.Combobox(self.inputFrame, width = 15, font = ("Arial",15))
    self.itemIn.grid( pady=30, row=0, column=1)

    # Load items from Db For suggestions

    con = pymysql.connect(host="localhost", user="root", password="root", database="billdb")
    cur = con.cursor()
    cur.execute("SELECT item_name FROM item")
    items = [row[0] for row in cur.fetchall()]
    con.close()

    self.itemIn['values'] = items
    self.itemIn.set('')

    self.itemIn.bind("<<ComboboxSelected>>", self.show_stock)


    quant = tk.Label(self.inputFrame, text = "Item Quantity : ", bg = "light gray", font = ("Ariel", 15, "bold"))
    quant.grid(row = 1, column=0, padx = 10, pady=30)
    self.quantIn = tk.Entry(self.inputFrame, width = 15, bd=2, font = ("Arial",15))
    self.quantIn.grid( pady=30, row=1, column=1)  

# ============Buttons=============

    purchaseBtn = tk.Button(self.inputFrame, command = self.purchase, text = "Purchase", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    purchaseBtn.grid(row = 2, column=0, padx = 20, pady=70)

    printBillBtn = tk.Button(self.inputFrame,command=self.print_bill, text = "Print Bill", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    printBillBtn.grid(row = 2, column=1, padx = 20, pady=70)

    addBtn = tk.Button(self.inputFrame, command=self.add_fun,text = "Add Item", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    addBtn.grid(row = 3, column=0, padx = 20,pady=70)

    exitBtn = tk.Button(self.inputFrame,command = self.exit_app, text = "Exit", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    exitBtn.grid(row = 3, column=1, padx = 20, pady=70)

    # ============Detail Frame===============

    self.detailFrame = tk.Frame(self.root, bg = "light gray", bd = 5, relief = "groove")
    self.detailFrame.place(x=430, y = 90, width= 840, height=550)    

    # Use a valid Tk color name or hex code; "clay" is not a standard color

    self.list = tk.Listbox(self.detailFrame, bg = "light blue", font=("Arial",15), bd=3,relief="sunken", width=72, height = 21)
    self.list.grid(row = 0, column=0, padx=10,pady=10)

# =================Function to add the items in the Add Frame============

  def add_fun(self):
    self.addFrame = tk.Frame(self.root, bg = "light green", bd = 5, relief = "groove")
    self.addFrame.place(x=430, y = 90, width= 400, height=550)
   
  #  ===========Lable for Item==============

    itemName = tk.Label(self.addFrame, text = "Item Name : ", bg = "light green", font = ("Ariel", 15, "bold"))
    itemName.grid(row = 0, column=0, padx = 10, pady=30)

    self.itemNameIn = ttk.Combobox(self.addFrame, textvariable=self.item_name, width = 15, font = ("Arial",15))
    self.itemNameIn.grid( pady=30, row=0, column=1)

    con = pymysql.connect(host="localhost", user="root", password="root", database="billdb")
    cur = con.cursor()
    cur.execute("SELECT item_name FROM item")
    items = [row[0] for row in cur.fetchall()]
    con.close()

    self.itemNameIn['values'] = items   # dropdown suggestions
    self.itemNameIn.set('') 
    self.itemNameIn.bind("<<ComboboxSelected>>", self.show_item_details)

    itemQuant = tk.Label(self.addFrame, text = "Item Quantity : ", bg = "light green", font = ("Ariel", 15, "bold"))
    itemQuant.grid(row = 1, column=0, padx = 10, pady=30)
    self.itemQuantIn = tk.Entry(self.addFrame, textvariable=self.item_quant, width = 15, bd=2, font = ("Arial",15))
    self.itemQuantIn.grid( pady=30, row=1, column=1)

    itemPrice = tk.Label(self.addFrame, text = "Item Price : ", bg = "light green", font = ("Ariel", 15, "bold"))
    itemPrice.grid(row = 2, column=0, padx = 10, pady=30)
    self.itemPriceIn = tk.Entry(self.addFrame, textvariable=self.item_price, width = 15, bd=2, font = ("Arial",15))
    self.itemPriceIn.grid( pady=30, row=2, column=1)
    
    # ========================Buttons for Add Frame============

    okBtn = tk.Button(self.addFrame,command=self.insert_fun ,text = "O K", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    okBtn.grid(row = 3, column=0, padx = 40, pady=12)
   
    editBtn = tk.Button(self.addFrame, command=self.edit,text = "Edit", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    editBtn.grid(row = 4, column=0, padx = 40, pady=12)

    deleteBtn = tk.Button(self.addFrame, command=self.delete,text = "Delete", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    deleteBtn.grid(row = 5, column=0, padx = 40, pady=12)

    closeBtn = tk.Button(self.addFrame, command=self.close,text = "Close", bd = 2, relief="raised", bg = "sky blue", font=("Ariel", 15, "bold"), width=8)
    closeBtn.grid(row = 6, column=0, padx = 40, pady=12)

    # =================Show Item Details=============

  def show_item_details(self, event=None):
    item = self.itemNameIn.get()
    if not item:
        return

    try:
        con = pymysql.connect(host="localhost", user="root", password="root", database="billdb")
        cur = con.cursor()
        cur.execute("SELECT item_price, item_quant FROM item WHERE item_name=%s", (item,))
        data = cur.fetchone()
        con.close()

        if data:
            # Auto-fill price and quantity fields
            self.itemPriceIn.delete(0, tk.END)
            self.itemPriceIn.insert(0, str(data[0]))

            self.itemQuantIn.delete(0, tk.END)
            self.itemQuantIn.insert(0, str(data[1]))
        else:
            tk.messagebox.showerror("Error", "Item not found in database")
    except Exception as e:
        tk.messagebox.showerror("Error", str(e))

# =======================Close the Add Item Box=============

  def close(self):
    self.addFrame.destroy()

# ================Delete Data from MySql==============

  def delete(self):
    con = pymysql.connect(
      host="localhost",
      user = "root",
      password="root",
      database="billdb"
    )
    cur = con.cursor()
    name = self.item_name.get()
    price = self.item_price.get()
    quant = self.item_quant.get()
    if not name:
      tk.messagebox.showwarning("Warning", "Enter item name to edit")
      con.close()
      return
    try:
      if tk.messagebox.askyesno("Confirm", f"Delete item '{name}'?"):
        cur.execute("DELETE FROM item WHERE item_name=%s", (name,))
        con.commit()
        if cur.rowcount == 0:
          tk.messagebox.showinfo("Info", "No item found with that name.")
        else:
          tk.messagebox.showinfo("Success", "Item deleted successfully")
    except Exception as e:
      tk.messagebox.showerror("Error", str(e))
    finally:
      con.close()
      self.clear()

# ==================Edit Data from msSql============

  def edit(self):
    con = pymysql.connect(
      host="localhost",
      user = "root",
      password="root",
      database="billdb"
    )
    cur = con.cursor()
    name = self.item_name.get()
    price = self.item_price.get()
    quant = self.item_quant.get()
    if not name:
      tk.messagebox.showwarning("Warning", "Enter item name to edit")
      con.close()
      return
    try:
      cur.execute("UPDATE item SET item_price=%s, item_quant=%s WHERE item_name=%s", (price, quant, name))
      con.commit()
      if cur.rowcount == 0:
        tk.messagebox.showinfo("Info", "No item found with that name.")
      else:
        tk.messagebox.showinfo("Success", "Item updated successfully")
    except Exception as e:
      tk.messagebox.showerror("Error", str(e))
    finally:
      con.close()
      self.clear()

      # ==========Exit App============

  def exit_app(self):
    if tk.messagebox.askyesno("Exit", "Do you really want to exit?"):
        self.root.destroy()

# ================Insert data in MySql============

  def insert_fun(self):
    con = pymysql.connect(
      host="localhost",
      user = "root",
      password="root",
      database="billdb"
    )
    cur= con.cursor()

    cur.execute("INSERT INTO item VALUES (%s,%s,%s)", (self.item_name.get(), self.item_price.get(), self.item_quant.get()))
    con.commit()
    tk.messagebox.showinfo("Success", "Item added successfully")
    con.close()
    self.clear()

# ==============Clear the prev Data from Screen=========

  def clear(self):
    self.item_name.set("")
    self.item_price.set(0)
    self.item_quant.set(0)

# ============Purchase===========
  def purchase(self):
    item = self.itemIn.get()
    quant = int(self.quantIn.get())

    con = pymysql.connect(host = "localhost", user = "root", password = "root", database = "billdb")
    cur = con.cursor()
    cur.execute("select item_price, item_quant from item where item_name = %s",item)
    data = cur.fetchone()
    if data:
      if data[1] >= quant:
        amount = data[0]*quant
        self.total.set(self.total.get() + amount)
        singleItem = f"Price of {quant} {item} is : {amount}"
        self.list.insert(tk.END, singleItem)
        self.clear_inputFrame()
        update = data[1] - quant
        cur.execute("update item set item_quant =%s where item_name = %s", (update, item))
        con.commit()
        con.close()
      else:  
           tk.messagebox.showerror("Error", "lesser stock")
           self.clear_inputFrame()
    else:
      tk.messagebox.showerror("Error", "Invalid item name")
      self.clear_inputFrame()

      #  clear intput frame
  def clear_inputFrame(self):
    self.itemIn.set('')
    self.quantIn.delete(0,tk.END)
    

# ==========Print Bill==========

  def print_bill(self):
    line = "________________________________"
    self.list.insert(tk.END, line)
    print_bill = f"Total Bill is _______________ : , {self.total.get()}"
    self.list.insert(tk.END, print_bill)

# ===========reset Total==========
    self.total.set(0)

# =============Show the Stock===============
  def show_stock(self, event=None):
    item = self.itemIn.get()
    if not item:
        return

    con = pymysql.connect(host="localhost", user="root", password="root", database="billdb")
    cur = con.cursor()
    cur.execute("SELECT item_quant FROM item WHERE item_name=%s", (item,))
    data = cur.fetchone()
    con.close()

    if data:
        # Show available stock in quantity field
        self.quantIn.delete(0, tk.END)
        self.quantIn.insert(0, str(data[0]))
    else:
        tk.messagebox.showerror("Error", "Item not found in database")


root = tk.Tk()
obj = pos(root)
root.mainloop()