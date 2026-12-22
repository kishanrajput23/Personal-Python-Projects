from tkinter import *
from tkinter import ttk

from deep_translator import GoogleTranslator, MyMemoryTranslator

root = Tk()
root.geometry('1080x400')
root.resizable(0, 0)
root.title("Project Gurukul--Language Translator")
root.config(bg='ghost white')

# heading
Label(root, text="LANGUAGE TRANSLATOR", font="arial 20 bold", bg='white smoke').pack()
Label(root, text="Project Gurukul", font='arial 20 bold', bg='white smoke', width='20').pack(side='bottom')


# INPUT AND OUTPUT TEXT WIDGET
Label(root, text="Enter Text", font='arial 13 bold', bg='white smoke').place(x=200, y=60)
Input_text = Text(root, font='arial 10', height=11, wrap=WORD, padx=5, pady=5, width=60)
Input_text.place(x=30, y=100)


Label(root, text="Output", font='arial 13 bold', bg='white smoke').place(x=780, y=60)
Output_text = Text(root, font='arial 10', height=11, wrap=WORD, padx=5, pady=5, width=60)
Output_text.place(x=600, y=100)


##################
# {'english': 'en', 'hindi': 'hi', ...}
LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
language = list(LANGUAGES)

src_lang = ttk.Combobox(root, values=['auto detect'] + language, width=22)
src_lang.place(x=20, y=60)
src_lang.set('auto detect')

dest_lang = ttk.Combobox(root, values=language, width=22)
dest_lang.place(x=890, y=60)
dest_lang.set('choose output language')
########################################  Define function #######


def show_output(text):
    Output_text.delete(1.0, END)
    Output_text.insert(END, text)


def Translate():
    text = Input_text.get(1.0, END).strip()
    source = src_lang.get()
    target = dest_lang.get()
    if not text:
        return show_output("Please enter some text to translate.")
    if target not in LANGUAGES:
        return show_output("Please choose an output language.")
    source = 'auto' if source == 'auto detect' else source

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
    except Exception:
        # Google sometimes rate-limits free requests; MyMemory is a free backup (needs a known source language)
        try:
            translated = MyMemoryTranslator(source=source if source != 'auto' else 'english',
                                            target=target).translate(text)
        except Exception as error:
            translated = f"Translation failed: {error}\nCheck your internet connection and try again."
    show_output(translated)


##########  Translate Button ########
trans_btn = Button(root, text='Translate', font='arial 12 bold', pady=5, command=Translate,
                   bg='royal blue1', activebackground='sky blue')
trans_btn.place(x=490, y=180)


root.mainloop()
