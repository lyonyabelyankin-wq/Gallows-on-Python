from random import choice
from tkinter import *
from Button import *
import menu
def mouse_motion(e):
    global mouse_x, mouse_y
    mouse_x, mouse_y = e.x, e.y
    if game_over ==0:
        for i in mode:
            if buttons[i].get_x()<= mouse_x <= buttons[i].get_x()+BUTTON_SIZE and buttons[i].get_y()<= mouse_y <= buttons[i].get_y()+BUTTON_SIZE:
                buttons[i].update_button('chosen')
            else:
                buttons[i].update_button('white')
def mouse_click(e):
    global steps, attemps, game_over
    if game_over == 0:
        for i in mode:
            if buttons[i].get_x() <= mouse_x <= buttons[i].get_x() + BUTTON_SIZE and buttons[i].get_y() <= mouse_y <= buttons[i].get_y() + BUTTON_SIZE:
                check_for_letter(i)
                break
def check_for_letter(i):
    global attemps, game_over
    if not game_over:
        if i in word:
            buttons[i].update_button('correct')
            word_update(i)  
        else:
            buttons[i].update_button('wrong')
            attemps -= 1
            canvas.itemconfig(number_id, text=f'Попыток: {attemps}')
            if attemps <= 0:
                game_over = True
                canvas.itemconfig(word_id, text='Вы проиграли! :(')
def game_controller(event):
    letter = event.char
    if letter in mode:
        check_for_letter(letter)
    if event.keycode == menu.KEY_ESC:
        menu.change()             
def key_press(event):
    if menu.mode:
        menu.controller(event)
        if menu.new_word:
            
            word_generation(words, word_id)
            menu.new_word = False
            
    else:
        game_controller(event)
def word_generation(words, id):
    global word, hidden_word, game_over, attemps, steps, runs
    runs += 1
    word = choice(words)
    hidden_word = '_'*len(word)
    canvas.itemconfig(id, text=hidden_word)
    if runs > 1:
        game_over = False
        attemps = 6
        steps = 0
        
        canvas.itemconfig(number_id, text=f'Попыток: {attemps}')
        for i in buttons:
            buttons[i].update_button('again')
def word_update(letter):
    global hidden_word, game_over
    a = list(hidden_word)
    indexes = [i for i in range(len(word)) if word[i]==letter]
    for j in indexes:
        a[j] = letter
    hidden_word = ''.join(a)
    canvas.itemconfig(word_id, text=hidden_word)
    if hidden_word == word:
        canvas.itemconfig(number_id, text='Победа!')
        game_over = True
words = [x[:-1] for x in open('words.txt')]
rus_letters = sorted('йцукенгшщзхъфывапролджэячсмитьбюё')
eng_letters = sorted('qwertyuiopasdfghjklzxcvbnm')
mode = rus_letters
attemps = 6
steps = 0
runs = 0
mouse_x = mouse_y = 0
game_over = False
window = Tk()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
width = 900
height = 800
x = screen_width // 2 - width // 2
y = screen_height // 2 - height // 2
window.title('Угадайте слово!')
window.geometry(f'{width}x{height}+{x}+{y}')
canvas = Canvas(window, width=width, height=height, background='white')
canvas.create_line(0, height//2, width, height//2)
word = None
hidden_word = None
word_id = canvas.create_text(width//2, height//4, text=hidden_word, font="Arial 20", anchor=CENTER)
number_id = canvas.create_text(width//8*7, height//8, text=f'Попыток: {attemps}', font="Arial 20", anchor=CENTER)
buttons = {}
i = 0
for y in range(height//2, height, BUTTON_SIZE):
    for x in range(0, width, BUTTON_SIZE):
        try:
            symbol = mode[i]
            button = Key(canvas, symbol.upper(), x, y)
            buttons[mode[i]]= button
            i += 1
        except:
            break
canvas.pack(expand=True, fill=BOTH)
menu.create(window, width, height, canvas, titl='Угадайте слово!',
             options=['Продолжить игру','Заново','Функция в разработке...','Функция в разработке...', 'Выход'])
word_generation(words, word_id)
window.bind('<Button>', mouse_click)
canvas.bind('<Motion>', mouse_motion)
window.bind('<Key>', key_press)
window.mainloop()
print('Если вам понравилась игра, оставьте отзыв на сайте разработчика')