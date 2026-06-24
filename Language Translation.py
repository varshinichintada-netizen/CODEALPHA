from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

translator = Translator()

# Translate Function
def translate_text():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    src = source_lang.get()
    dest = target_lang.get()

    try:
        translated = translator.translate(
            text,
            src=LANGUAGES_REVERSE[src],
            dest=LANGUAGES_REVERSE[dest]
        )

        output_text.delete("1.0", END)
        output_text.insert(END, translated.text)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Copy Function
def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", END))
    messagebox.showinfo("Copied", "Translated text copied!")

# Reverse language dictionary
LANGUAGES_REVERSE = {v.title(): k for k, v in LANGUAGES.items()}

# Main Window
root = Tk()
root.title("Language Translation Tool")
root.geometry("650x500")

Label(root, text="Language Translation Tool",
      font=("Arial", 18, "bold")).pack(pady=10)

# Input
Label(root, text="Enter Text").pack()

input_text = Text(root, height=6, width=60)
input_text.pack()

# Language Selection
frame = Frame(root)
frame.pack(pady=10)

source_lang = ttk.Combobox(
    frame,
    values=sorted(LANGUAGES_REVERSE.keys()),
    width=20
)
source_lang.set("English")
source_lang.grid(row=0, column=0, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=sorted(LANGUAGES_REVERSE.keys()),
    width=20
)
target_lang.set("Hindi")
target_lang.grid(row=0, column=1, padx=10)

Button(frame, text="Translate",
       command=translate_text).grid(row=0, column=2, padx=10)

# Output
Label(root, text="Translated Text").pack()

output_text = Text(root, height=6, width=60)
output_text.pack()

Button(root, text="Copy Text",
       command=copy_text).pack(pady=10)

root.mainloop()