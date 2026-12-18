import customtkinter as ctk
window = ctk.CTk()
count=0
window.geometry('800x700')
window.configure(fg_color="#000000")
cursive_font = ctk.CTkFont(family="Consolas", size=24)

window.columnconfigure(0, weight=6)
window.columnconfigure(1, weight=6)
window.columnconfigure(2, weight=6)
window.columnconfigure(3, weight=6)
window.columnconfigure(4, weight=6)
window.columnconfigure(5, weight=6)

text_box_frame=ctk.CTkFrame(window)
text_box_frame.grid(row=0, column=0, columnspan=6, sticky='we')
text_box_frame.configure(fg_color="#080610", border_color="#302044")
text_box_frame.columnconfigure(0, weight=10)
text_box_frame.columnconfigure(1, weight=10)
text_box_frame.columnconfigure(2, weight=10)
text_box_frame.columnconfigure(3, weight=10)
text_box_frame.columnconfigure(4, weight=10)
text_box_frame.columnconfigure(5, weight=10)
text_box_frame.columnconfigure(6, weight=10)
def text_box1():
    text1 = ctk.CTkTextbox(text_box_frame, height=50, corner_radius=5,
                           font=cursive_font)
    text1.grid(row=0, column=2, columnspan=8, sticky='we')
    text1.configure(fg_color="#080610", text_color="#FFFFFF",
                    border_color="#302044", border_width=1)
    return text1


def text_box2():
    text2 = ctk.CTkTextbox(text_box_frame, height=50, corner_radius=5,
                           font=cursive_font)
    text2.grid(row=2, column=2, columnspan=8, sticky='we')
    text2.configure(fg_color="#080610", text_color="#FFFFFF",
                    border_color="#302044", border_width=1)
    return text2


def labal1_function():
    label1 = ctk.CTkLabel(text_box_frame, text='1st NUMBER', height=50,
                          corner_radius=5, font=(cursive_font))
    label1.grid(row=0, column=0, columnspan=2, sticky='we')
    label1.configure(fg_color='#080610', text_color='#B9A5D6')
    return label1


def label2_function():
    label2 = ctk.CTkLabel(text_box_frame, height=50, text='2nd NUMBER',
                          corner_radius=5, font=(cursive_font))
    label2.grid(row=2, column=0, columnspan=2, sticky='we')
    label2.configure(fg_color='#080610', text_color='#B9A5D6')
    return label2


def result():
    result1 = ctk.CTkTextbox(
        window, height=50, corner_radius=5, wrap='none', font=cursive_font)
    result1.grid(row=8, column=0, columnspan=6, sticky='we')
    result1.configure(fg_color='#080610', text_color='#FFFFFF',
                      border_color='#302044', border_width=1)
    return result1


def get(text1, result1, text2):
    try:
        number1 = int(text1.get('1.0', 'end-1c'))
        number2 = int(text2.get('1.0', 'end-1c'))
    except ValueError:
        result1.delete('1.0', 'end')
        result1.insert('1.0', 'Please choose a number')
        return None

    return number1, number2


def add(text1, text2, result1):
    def calculate_add():
        numbers = get(text1, result1, text2)
        if numbers is not None:
            number1, number2 = numbers
            result1.delete('1.0', 'end')
            result1.insert('1.0', str(number1 + number2))

    add_button = ctk.CTkButton(
        window, text='+', command=calculate_add, corner_radius=5, font=(cursive_font))
    add_button.grid(column=0, row=3, columnspan=1, sticky='news')
    add_button.configure(fg_color='#5425A8', hover_color='#6738BE',
                         text_color='#FFFFFF', border_color='#302044')


def multi(text1, text2, result1):
    def calculate_multi():
        numbers = get(text1, result1, text2)
        if numbers is not None:
            number1, number2 = numbers
            result1.delete('1.0', 'end')
            result1.insert('1.0', str(number1 * number2))

    multi_button = ctk.CTkButton(
        window, text='*', command=calculate_multi, corner_radius=5, font=(cursive_font))

    multi_button.grid(column=1, row=3, columnspan=1, sticky='news')

    multi_button.configure(fg_color='#5425A8', hover_color='#6738BE',
                           text_color='#FFFFFF', border_color='#302044')


def sub(text1, text2, result1):
    def calculate_sub():
        numbers = get(text1, result1, text2)
        if numbers is not None:
            number1, number2 = numbers
            result1.delete('1.0', 'end')
            result1.insert('1.0', str(number1 - number2))

    sub_button = ctk.CTkButton(
        window, text='-', command=calculate_sub, corner_radius=5,
        font=cursive_font)

    sub_button.grid(column=2, row=3, columnspan=1, sticky='news')

    sub_button.configure(fg_color='#5425A8', hover_color='#6738BE',
                         text_color='#FFFFFF', border_color='#302044')


def div(text1, text2, result1):
    def calculate_div():
        numbers = get(text1, result1, text2)
        if numbers is not None:
            number1, number2 = numbers
            try:
                result1.delete('1.0', 'end')
                result1.insert('1.0', str(number1 / number2))
            except ZeroDivisionError:
                result1.delete('1.0', 'end')
                result1.insert('1.0', 'Mathematical Error')

    div_button = ctk.CTkButton(
        window, text='/', command=calculate_div, corner_radius=5, font=(cursive_font))

    div_button.grid(column=3, row=3, columnspan=3, sticky='we')

    div_button.configure(fg_color='#5425A8', hover_color='#6738BE',
                         text_color='#FFFFFF', border_color='#302044')


def clear(text1, text2, result1):
    text1.delete('1.0', 'end-1c')
    text2.delete('1.0', 'end-1c')
    result1.delete('1.0', 'end')


def erase(text1, text2, result1):
    erase_button = ctk.CTkButton(window, text='erase', font=(
        'Consolas', 16), command=lambda: clear(text1, text2, result1),)
    erase_button.grid(column=0, row=10, columnspan=7, sticky='nwes')
    erase_button.configure(fg_color='#7D1635', hover_color='#98244A',
                           text_color='#FFFFFF', border_color='#302044')


def exit_button():
    exit_button = ctk.CTkButton(
        window, text="Exit", command=window.destroy, corner_radius=5,
        font=cursive_font)

    exit_button.grid(row=11, column=0, columnspan=8, sticky='news')

    exit_button.configure(fg_color='#813EFF', hover_color='#965EFF',
                          text_color='#FFFFFF', border_color='#302044')



def compile():
    text1 = text_box1()
    text2 = text_box2()
    result1 = result()
    labal1_function()
    label2_function()
    exit_button()
    add(text1, text2, result1)
    multi(text1, text2, result1)
    sub(text1, text2, result1)
    div(text1, text2, result1)
    erase(text1, text2, result1)
    clear(text1, text2, result1)



compile()
window.mainloop()