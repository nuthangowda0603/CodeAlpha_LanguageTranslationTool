import tkinter as tk
from tkinter import ttk, messagebox
import requests

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Tamil": "ta",
    "Telugu": "te"
}

def translate_text():
    text = input_box.get("1.0", tk.END).strip()
    src = languages[src_lang.get()]
    tgt = languages[tgt_lang.get()]

    if not text:
        messagebox.showwarning("Empty Input", "Please enter text to translate!")
        return

    url = f"https://api.mymemory.translated.net/get?q={text}&langpair={src}|{tgt}"
    response = requests.get(url)
    data = response.json()
    result = data["responseData"]["translatedText"]

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state="disabled")

def copy_result():
    text = output_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty", "Nothing to copy!")
        return
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied!", "Translation copied to clipboard!")

root = tk.Tk()
root.title("Language Translator")
root.geometry("500x450")
root.resizable(False, False)

tk.Label(root, text="🌐 Language Translator", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Source Language:").pack()
src_lang = ttk.Combobox(root, values=list(languages.keys()), state="readonly", width=30)
src_lang.set("English")
src_lang.pack(pady=5)

tk.Label(root, text="Enter Text:").pack()
input_box = tk.Text(root, height=5, width=50)
input_box.pack(pady=5)

tk.Label(root, text="Target Language:").pack()
tgt_lang = ttk.Combobox(root, values=list(languages.keys()), state="readonly", width=30)
tgt_lang.set("Hindi")
tgt_lang.pack(pady=5)

tk.Button(root, text="Translate", font=("Arial", 12, "bold"), bg="blue", fg="white", command=lambda: translate_text()).pack(pady=10)

tk.Label(root, text="Translation:").pack()
output_box = tk.Text(root, height=5, width=50, state="disabled", bg="#f0f0f0")
output_box.pack(pady=5)

tk.Button(root, text="Copy", command=lambda: copy_result()).pack(pady=5)

root.mainloop()