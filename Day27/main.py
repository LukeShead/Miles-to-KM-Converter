from tkinter import *
import Playgroud
window = Tk()

window.title("First ever GUI")
window.minsize(width=300, height=200)
window.config(padx=20, pady=20)

def calculate():
    mile_num = float(input.get())
    km_num["text"] = round(mile_num * 1.609, 0)

equal_to = Label(text="is equal to")
equal_to.grid(column=0, row=1)

input = Entry(width=10)
input.grid(column=1, row=0)

km_num = Label(text="0")
km_num.grid(column=1, row=1)

miles_label = Label(text= "Miles")
miles_label.grid(column=2, row=0)

button = Button(text="Calculate", command=calculate)
button.grid(column=1, row= 2)

km_label = Label(text="Km")
km_label.grid(column=2, row=1)





# my_label["text"] = "New Label"
# my_label.config(text="Newer Label")
# def button_clicked():
#     print("you clicked me")
#     # my_label["text"] = input.get()









window.mainloop()