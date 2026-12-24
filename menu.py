from tkinter import N
def menu_enter():
    global new_word, changing_language
    if _menu_current_index == 1:
        new_word = True
    elif _menu_current_index == 2:
        changing_language = True
    elif _menu_current_index == 4:
        window.destroy()
    print(_menu_current_index)
    change()
def controller(event):
    if event.keycode == KEY_UP:
        _up_down(-1)
    elif event.keycode == KEY_DOWN:
        _up_down(1)
    elif event.keycode == KEY_ESC or (event.keycode == KEY_ENTER and _menu_current_index == 0):
        change()
    elif event.keycode == KEY_ENTER:
        menu_enter()

def _up_down(move_index):
    global _menu_current_index
    _menu_current_index += move_index
    if _menu_current_index < 0:
        _menu_current_index = len(_menu_options) - 1
    elif _menu_current_index > len(_menu_options_id)-1:
        _menu_current_index = 0
    _update()
def change():
    global mode
    mode = not mode
    _update()
def create(w, window_width, window_height, canv, titl='', options=['Возврат в игру']):
    global _menu_options, _menu_options_id, canvas, _bg, window, t, _menu_current_index, _menu_options_id
    _menu_options = options
    window = w
    canvas = canv
    t = titl
    _menu_current_index = 0
    _bg = canvas.create_rectangle(0, 0, window_width, window_height, fill='white')
    size_font = 25
    offset = size_font * 2 # для отсупов между пунктами меню
    current_offset = (window_height - offset * len(_menu_options)) // 2
    _menu_options_id = []
    for menu_option in _menu_options:
        option_id = canvas.create_text(window_width//2,
                                       current_offset,
                                       anchor=N,
                                       font=('Arial', size_font),
                                       text=menu_option)
        _menu_options_id.append(option_id)
        current_offset += offset
    _update()

def _update():
    try:
        for menu_index in range(len(_menu_options_id)):
            element_id = _menu_options_id[menu_index]
            if mode:
                canvas.itemconfig(element_id, state='normal')
                if menu_index == _menu_current_index:
                    canvas.itemconfig(_menu_options_id[menu_index], fill='blue')
                else:
                    canvas.itemconfig(_menu_options_id[menu_index], fill='black')
            else:
                canvas.itemconfig(element_id, state='hidden')
        if not mode:
            canvas.itemconfig(_bg, state='hidden')
            window.title(t)
        else:
            canvas.itemconfig(_bg, state='normal')
            window.title('Главное меню')
    except:
        print(Exception)
def delete():
    for menu_option_id in _menu_options_id:
        canvas.delete(menu_option_id)
    canvas.delete(_bg)
mode = False

_menu_options = None
_menu_current_index = 0
_menu_options_id = None
KEY_UP = 38
KEY_DOWN = 40
KEY_ESC = 27
KEY_ENTER = 13
window = None
canvas = None
_bg = None
t = None
new_word = False
changing_language = False