from tkinter import *
from tkinter import messagebox, filedialog

root = Tk()
root.title("Invoice Generator with GST")
root.geometry("950x600")
root.resizable(False, False)

# ---------------- Variables ----------------
item_name = StringVar()
qty = IntVar()
price = DoubleVar()
gst = DoubleVar(value=18)   # Default GST 18%

cart = []

# ---------------- Functions ----------------
def add_item():
    if item_name.get() == "" or qty.get() == 0 or price.get() == 0:
        messagebox.showerror("Error", "Enter all item details")
        return

    item = {
        "name": item_name.get(),
        "qty": qty.get(),
        "price": price.get()
    }

    cart.append(item)

    # Show item in listbox
    item_list.insert(END, f"{item['name']}  Qty:{item['qty']}  ₹{item['price']}")

    messagebox.showinfo("Success", "Item added successfully")

    item_name.set("")
    qty.set(0)
    price.set(0)


# ✅ Delete Selected Item
def delete_selected():
    if item_list.curselection() == ():
        messagebox.showwarning("Warning", "Select an item to delete")
        return

    index = item_list.curselection()[0]
    cart.pop(index)
    item_list.delete(index)

    messagebox.showinfo("Deleted", "Selected item deleted successfully")


# ✅ Clear All Items
def clear_all():
    cart.clear()
    item_list.delete(0, END)
    invoice_area.delete(1.0, END)

    messagebox.showinfo("Cleared", "Invoice cleared successfully")


# ✅ Generate Invoice
def view_invoice():
    invoice_area.delete(1.0, END)

    if len(cart) == 0:
        messagebox.showwarning("Warning", "No items added")
        return

    invoice_area.insert(END, "========== INVOICE WITH GST ==========\n\n")

    invoice_area.insert(END, "S.No   Item Name     Qty    Price     Amount\n")
    invoice_area.insert(END, "---------------------------------------------\n")

    subtotal = 0
    for i, item in enumerate(cart, start=1):
        amount = item["qty"] * item["price"]
        subtotal += amount

        invoice_area.insert(
            END,
            f"{i:<6} {item['name']:<12} {item['qty']:<6} ₹{item['price']:<8} ₹{amount:.2f}\n"
        )

    gst_amount = subtotal * (gst.get() / 100)
    cgst = gst_amount / 2
    sgst = gst_amount / 2
    total = subtotal + gst_amount

    invoice_area.insert(END, "\n---------------------------------------------\n")
    invoice_area.insert(END, f"Subtotal : ₹{subtotal:.2f}\n")
    invoice_area.insert(END, f"CGST     : ₹{cgst:.2f}\n")
    invoice_area.insert(END, f"SGST     : ₹{sgst:.2f}\n")
    invoice_area.insert(END, f"Total    : ₹{total:.2f}\n")
    invoice_area.insert(END, "=============================================\n")


# ✅ Save Invoice to File (Unique Feature)
def save_invoice():
    if invoice_area.get(1.0, END).strip() == "":
        messagebox.showwarning("Warning", "Generate invoice first")
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text File", "*.txt")]
    )

    if file:
        with open(file, "w") as f:
            f.write(invoice_area.get(1.0, END))

        messagebox.showinfo("Saved", "Invoice saved successfully!")


# ---------------- UI ----------------
Label(root, text="Invoice Generator with GST", font=("Arial", 18, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack()

Label(frame, text="Item Name").grid(row=0, column=0, padx=10, pady=5)
Entry(frame, textvariable=item_name).grid(row=0, column=1)

Label(frame, text="Quantity").grid(row=1, column=0, padx=10, pady=5)
Entry(frame, textvariable=qty).grid(row=1, column=1)

Label(frame, text="Price").grid(row=2, column=0, padx=10, pady=5)
Entry(frame, textvariable=price).grid(row=2, column=1)

Label(frame, text="GST %").grid(row=3, column=0, padx=10, pady=5)
Entry(frame, textvariable=gst).grid(row=3, column=1)

Button(frame, text="Add Item", command=add_item,
       bg="blue", fg="white", width=15).grid(row=4, column=0, pady=10)

Button(frame, text="Generate Invoice", command=view_invoice,
       bg="green", fg="white", width=15).grid(row=4, column=1)

Button(frame, text="Delete Selected Item", command=delete_selected,
       bg="orange", fg="white", width=20).grid(row=5, column=0, columnspan=2)

Button(frame, text="Save Invoice", command=save_invoice,
       bg="purple", fg="white", width=15).grid(row=6, column=0, pady=10)

Button(frame, text="Clear All", command=clear_all,
       bg="red", fg="white", width=15).grid(row=6, column=1)

# ---------------- Item List Box ----------------
Label(root, text="Added Items (Interactive List)", font=("Arial", 12, "bold")).pack()

item_list = Listbox(root, width=80, height=5)
item_list.pack(pady=5)

# ---------------- Invoice Area ----------------
invoice_area = Text(root, width=110, height=15)
invoice_area.pack(pady=10)

root.mainloop()
