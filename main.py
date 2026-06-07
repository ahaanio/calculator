from tkinter import *
from tkmacosx import Button
import math
import re

tk = Tk()
tk.geometry('295x435')
tk.title('Calculator App')

frame = Frame(tk)
frame.pack()

space_label = Label(frame, text= '\n')
space_label.pack()

entry = Entry(frame, font = 'TNR 15')
entry.pack()

ans = 0

last_entry = entry
def on_focus_in(event):
    global last_entry
    last_entry = event.widget

entry.bind('<FocusIn>', on_focus_in)

def answer():
    try:
        global ans
        expr = entry.get().strip()
        if not expr:
            return
        expr = re.sub(r'\bans\b', str(ans), expr, flags=re.IGNORECASE)
        expr = re.sub(r'(?:π|pi)\s*\(', r'math.pi*(', expr, flags=re.IGNORECASE)
        expr = re.sub(r'(?<=\d)\s*(?:π|pi)\b', r'*math.pi', expr, flags=re.IGNORECASE)
        expr = re.sub(r'\b(?:π|pi)(?=\d)', r'math.pi*', expr, flags=re.IGNORECASE)
        expr = re.sub(r'(?:π|\bpi\b)', 'math.pi', expr, flags=re.IGNORECASE)
        expr = expr.replace('^', '**')
        expr = re.sub(r'(\d+(?:\.\d+)?)\%', r'(\1/100)', expr)
        expr = re.sub(r'√\s*(\d+(?:\.\d+)?|\([^()]*\))', r'math.sqrt(\1)', expr)
        result = eval(expr, {"__builtins__": None, "math": math})
        ans = result
        entry.delete(0, END)
        entry.insert(0, str(result))
    except ZeroDivisionError:
        entry.delete(0, END)
        entry.insert(0, 'Answer Undefined.')
    except Exception:
        entry.delete(0, END)
        entry.insert(0, 'Error')

def clear_all():
    entry.delete(0, END)

def delete_one():
    entry.delete(len(entry.get())-1, END)

def percent():
    entry.insert(END, '%')

def plus():
    entry.insert(END, '+')

def minus():
    entry.insert(END, '-')

def multiply():
    entry.insert(END, '*')

def divide():
    entry.insert(END, '/')

def equal():
    answer()

def point():
    entry.insert(END, '.')

def one():
    entry.insert(END, '1')

def two():
    entry.insert(END, '2')

def three():
    entry.insert(END, '3')

def four():
    entry.insert(END, '4')

def five():
    entry.insert(END, '5')

def six():
    entry.insert(END, '6')

def seven():
    entry.insert(END, '7')

def eight():
    entry.insert(END, '8')

def nine():
    entry.insert(END, '9')

def zero():
    entry.insert(END, '0')

def pos_neg():
    current = entry.get()
    if current.startswith('-'):
        entry.delete(0)
    else:
        entry.insert(0, '-')
def enter_key(event):
    equal()

def exponent():
    entry.insert(END, '^')

def sqrt():
    entry.insert(END, '√')

def pi():
    entry.insert(END, 'π')

def parenthesis1():
    entry.insert(END, '(')

def parenthesis2():
    entry.insert(END, ')')

def square():
    entry.insert(END, '^2')

def insert_ans():
    entry.insert(END, 'Ans')

def cube():
    entry.insert(END, '^3')

btn_row = Frame(frame)
btn_row.pack(pady = 10)

btn_row2 = Frame(frame)
btn_row2.pack(pady = 10)

btn_row3 = Frame(frame)
btn_row3.pack(pady = 10)

btn_row4 = Frame(frame)
btn_row4.pack(pady = 10)

btn_row5 = Frame(frame)
btn_row5.pack(pady = 10)

btn_row6 = Frame(frame)
btn_row6.pack(pady = 10)

btn_row7 = Frame(frame)
btn_row7.pack(pady = 10)

clear_button = Button(btn_row, text = 'AC', width = 50, 
                      fg = 'white', bg = 'red', command = clear_all)
clear_button.pack(side = LEFT, padx = 5)

delete_button = Button(btn_row, text = '⌫', width = 50,fg = 'white', 
                       bg = 'dark orange', command = delete_one)
delete_button.pack(side = LEFT, padx = 5)

percent_button = Button(btn_row, text = '%', width = 49, 
                        fg = 'white', bg = 'orange', command = percent)
percent_button.pack(side = LEFT, padx = 4)

divide_button = Button(btn_row, text = '/', width = 49, 
                       fg = 'white', bg = 'green', command = divide)
divide_button.pack(side = LEFT, padx = 4)

one_button = Button(btn_row2, text = '1', 
                    fg = 'white', bg = 'gray', command = one)
one_button.pack(side = LEFT, padx = 4)

two_button = Button(btn_row2, text = '2', 
                    fg = 'white', bg = 'gray', command = two)
two_button.pack(side = LEFT, padx = 4)

three_button = Button(btn_row2, text = '3', 
                      fg = 'white', bg = 'gray', command = three)
three_button.pack(side = LEFT, padx = 4)

plus_button = Button(btn_row2, text = '+', 
                     fg = 'white', bg = 'green', command = plus)
plus_button.pack(side = LEFT, padx = 4)

four_button = Button(btn_row3, text = '4', 
                     fg = 'white', bg = 'gray', command = four)
four_button.pack(side = LEFT, padx = 4)

five_button = Button(btn_row3, text = '5', 
                     fg = 'white', bg = 'gray', command = five)
five_button.pack(side = LEFT, padx = 4)

six_button = Button(btn_row3, text = '6', 
                    fg = 'white', bg = 'gray', command = six)
six_button.pack(side = LEFT, padx = 4)

minus_button = Button(btn_row3, text = '-', 
                      fg = 'white', bg = 'green', command = minus)
minus_button.pack(side = LEFT, padx = 4)

seven_button = Button(btn_row4, text = '7', 
                      fg = 'white', bg = 'gray', command = seven)
seven_button.pack(side = LEFT, padx = 4)

eight_button = Button(btn_row4, text = '8', 
                      fg = 'white', bg = 'gray', command = eight)
eight_button.pack(side = LEFT, padx = 4)

nine_button = Button(btn_row4, text = '9', 
                     fg = 'white', bg = 'gray', command = nine)
nine_button.pack(side = LEFT, padx = 4)

multiply_button = Button(btn_row4, text = '*', 
                         fg = 'white', bg = 'green', command = multiply)
multiply_button.pack(side = LEFT, padx = 4)

pos_neg_button = Button(btn_row5, text = '+/-', width = 51, 
                        fg = 'white', bg = 'gray', command = pos_neg)
pos_neg_button.pack(side = LEFT, padx = 4)

zero_button = Button(btn_row5, text = '0', 
                     fg = 'white', bg = 'gray', command = zero)
zero_button.pack(side = LEFT, padx = 4)

point_button = Button(btn_row5, text = '.', 
                      width = 53, fg = 'white', bg = 'gray', command = point)
point_button.pack(side = LEFT, padx = 4)

equal_button = Button(btn_row5, text = '=', 
                      fg = 'white', bg = 'green', command = equal)
equal_button.pack(side = LEFT, padx = 4)

square_button = Button(btn_row6, text = 'x^2', width = 52, 
                       fg = 'white', bg = 'blue', command = square)
square_button.pack(side = LEFT, padx = 4)

cube_button = Button(btn_row6, text = 'x^3', width = 50, 
                     fg = 'white', bg = 'blue', command = cube)
cube_button.pack(side = LEFT, padx = 4)

exponent_button = Button(btn_row6, text = 'x^y', 
                         width = 50, fg = 'white', 
                         bg = 'blue', command = exponent)
exponent_button.pack(side = LEFT, padx = 4)

root_button = Button(btn_row6, text = '√x', width = 52, 
                     fg = 'white', bg = 'blue', command = sqrt)
root_button.pack(side = LEFT, padx = 4)

paren1_button = Button(btn_row7, text = '(', width = 35, 
                       fg = 'white', bg = 'blue', command = parenthesis1)
paren1_button.pack(side = LEFT, padx = 4)

paren2_button = Button(btn_row7, text = ')', 
                       fg = 'white', width = 35, bg = 'blue', command = parenthesis2)
paren2_button.pack(side = LEFT, padx = 4)

pi_button = Button(btn_row7, text = 'π', 
                   width = 35, fg = 'white', bg = 'blue', command = pi)
pi_button.pack(side = LEFT, padx = 4)

ans_button = Button(btn_row7, text = 'Ans', 
                    width = 45, fg = 'white', bg ='blue', command = insert_ans)
ans_button.pack(side = LEFT, padx = 4)

exit_button = Button(btn_row7, text = 'EXIT', 
                     width = 50, fg = 'white', bg = 'red', command = tk.destroy)
exit_button.pack(side = LEFT, padx = 4)

name_label = Label(frame, text = 'Developed by:\nAhaan Narayan', font = 'TNR 10 italic')
name_label.pack(side = RIGHT)

tk.bind('<Return>', enter_key)

tk.mainloop()

