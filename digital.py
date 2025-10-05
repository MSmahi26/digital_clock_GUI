from tkinter import Label, Tk
import time

app_window = Tk()
app_window.title("Digital Clock")
app_window.geometry("600x200")  # slightly wider so text fits nicely
app_window.resizable(True, True)

text_font = ("Arial", 68, "bold")
background = "#d3e6e2"
foreground = "#4a2452"
border_width = 25

label = Label(app_window, font=text_font, bg=background, fg=foreground, bd=border_width)
label.pack(expand=True)  # Center the label both vertically and horizontally

def digital_clock():
    time_live = time.strftime("%H:%M:%S")  # Format with colons
    label.config(text=time_live)
    label.after(200, digital_clock)

digital_clock()
app_window.mainloop()
