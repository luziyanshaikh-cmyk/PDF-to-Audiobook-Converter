
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import fitz
import re
from gtts import gTTS
import os
import threading
import pyttsx3

pdf_path = ""

engine = None

def play_voice():
    text = text_area.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please upload a PDF first!")
        return

    speed = speed_slider.get()
    volume = volume_slider.get() / 100

    def speak():
        global engine
        engine = pyttsx3.init()
        engine.setProperty("rate", speed)
        engine.setProperty("volume", volume)
        engine.say(text)
        engine.runAndWait()

    threading.Thread(target=speak, daemon=True).start()

def stop_voice():
    global engine

    if engine:
        engine.stop()
        status_label.config(text="Voice stopped")


# Extract text from PDF
def extract_pdf_text():
    global pdf_path

    pdf_path = filedialog.askopenfilename(
        title="Select PDF File",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not pdf_path:
        return

    try:
        document = fitz.open(pdf_path)
        extracted_text = ""

        for page in document:
            text = page.get_text()
            text = re.sub(r'\s+', ' ', text).strip()

            if text:
                extracted_text += text + "\n\n"

        document.close()

        if not extracted_text.strip():
            messagebox.showwarning(
                "Empty PDF",
                "No readable text found in this PDF."
            )
            return

        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, extracted_text)

        status_label.config(text="PDF text extracted successfully!")

    except Exception as error:
        messagebox.showerror("Error", str(error))


# Generate audiobook
def generate_audiobook():

    text = text_area.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning(
            "Warning",
            "Please upload a PDF first!"
        )
        return

    output_path = filedialog.asksaveasfilename(
        initialdir="audio_output",
        defaultextension=".mp3",
        filetypes=[("MP3 Audio", "*.mp3")]
    )

    if not output_path:
        return

    os.makedirs("audio_output", exist_ok=True)

    status_label.config(text="Generating audiobook...")

    def convert():
        try:
            speech = gTTS(text=text, lang="en")
            speech.save(output_path)

            root.after(0, lambda: status_label.config(
                text="Audiobook generated successfully!"
            ))

            root.after(0, lambda: messagebox.showinfo(
                "Success",
                f"Audiobook saved at:\n{output_path}"
            ))

        except Exception as error:
            root.after(0, lambda: status_label.config(
                text="Generation failed!"
            ))

            root.after(0, lambda: messagebox.showerror(
                "Error", str(error)
            ))

    threading.Thread(target=convert, daemon=True).start()


# Main window
root = tk.Tk()
root.title("PDF to Audiobook Converter")
root.geometry("850x800")
root.configure(bg="#f2f2f2")


# Heading
heading = tk.Label(
    root,
    text="PDF TO AUDIOBOOK CONVERTER",
    font=("Arial", 20, "bold"),
    bg="#f2f2f2",
    fg="#333333"
)
heading.pack(pady=20)


# Upload button
upload_button = tk.Button(
    root,
    text="Upload PDF",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    command=extract_pdf_text
)
upload_button.pack(pady=10)


# Generate button
generate_button = tk.Button(
    root,
    text="Generate Audiobook (MP3)",
    font=("Arial", 12, "bold"),
    bg="#16a34a",
    fg="white",
    command=generate_audiobook
)
generate_button.pack(pady=10)

play_button = tk.Button(
    root,
    text="Play Voice",
    font=("Arial", 12, "bold"),
    bg="#7c3aed",
    fg="white",
    command=play_voice
)
play_button.pack(pady=5)

stop_button = tk.Button(
    root,
    text="Stop Voice",
    font=("Arial", 12, "bold"),
    bg="#dc2626",
    fg="white",
    command=stop_voice
)
stop_button.pack(pady=5)

speed_slider = tk.Scale(
    root,
    from_=80,
    to=250,
    orient=tk.HORIZONTAL,
    label="Voice Speed",
    length=300,
    bg="#f2f2f2"
)
speed_slider.set(150)
speed_slider.pack(pady=5)

volume_slider = tk.Scale(
    root,
    from_=0,
    to=100,
    orient=tk.HORIZONTAL,
    label="Volume",
    length=300,
    bg="#f2f2f2"
)
volume_slider.set(100)
volume_slider.pack(pady=5)

# Status
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 10),
    bg="#f2f2f2",
    fg="#333333"
)
status_label.pack(pady=5)


# Text area
text_area = scrolledtext.ScrolledText(
    root,
    width=95,
    height=23,
    font=("Arial", 10),
    wrap=tk.WORD
)
text_area.pack(padx=20, pady=15)


# Run application
root.mainloop()
