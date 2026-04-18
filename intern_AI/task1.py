import tkinter as tk
from tkinter import ttk, messagebox
import asyncio
import inspect

try:
    from googletrans import Translator
except ImportError:
    Translator = None

# Function to translate text
def translate_text():
    if Translator is None:
        messagebox.showerror(
            "Missing Dependency",
            "googletrans is not installed. Install it with: pip install googletrans==4.0.0-rc1",
        )
        return

    input_text = text_input.get("1.0", tk.END).strip()
    src_lang = source_lang.get()
    tgt_lang = target_lang.get()
    
    if not input_text:
        messagebox.showwarning("Warning", "Please enter text to translate!")
        return
    
    try:
        translated = translator.translate(input_text, src=src_lang, dest=tgt_lang)
        if inspect.isawaitable(translated):
            translated = asyncio.run(translated)

        translated_text = getattr(translated, "text", str(translated))
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, translated_text)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")

# Function to copy translated text
def copy_text():
    output_text = text_output.get("1.0", tk.END).strip()
    if not output_text:
        messagebox.showwarning("Warning", "No translated text to copy!")
        return

    root.clipboard_clear()
    root.clipboard_append(output_text)
    messagebox.showinfo("Copied", "Translated text copied to clipboard!")

# Function to speak translated text (optional)
def speak_text():
    output_text = text_output.get("1.0", tk.END).strip()
    if not output_text:
        messagebox.showwarning("Warning", "No translated text to speak!")
        return

    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(output_text)
        engine.runAndWait()
    except Exception as e:
        messagebox.showerror("Error", f"Text-to-speech failed: {e}")

translator = Translator() if Translator else None

# GUI Setup
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x400")

# Input Text
tk.Label(root, text="Enter Text:").pack()
text_input = tk.Text(root, height=5, width=70)
text_input.pack()

# Language selectors
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Source Language:").grid(row=0, column=0, padx=5)
source_lang = ttk.Combobox(frame, values=["en", "hi", "fr", "es"], width=10, state="readonly")
source_lang.set("en")
source_lang.grid(row=0, column=1)

tk.Label(frame, text="Target Language:").grid(row=0, column=2, padx=5)
target_lang = ttk.Combobox(frame, values=["hi", "en", "fr", "es"], width=10, state="readonly")
target_lang.set("hi")
target_lang.grid(row=0, column=3)

# Buttons
tk.Button(root, text="Translate", command=translate_text).pack(pady=5)
tk.Button(root, text="Copy", command=copy_text).pack(pady=5)
tk.Button(root, text="Speak", command=speak_text).pack(pady=5)

# Output Text
tk.Label(root, text="Translated Text:").pack()
text_output = tk.Text(root, height=5, width=70)
text_output.pack()

root.mainloop()
