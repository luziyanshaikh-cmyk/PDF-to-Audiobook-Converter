# PDF to Audiobook Converter

## Project Overview
The PDF to Audiobook Converter is a Python-based desktop application that converts PDF documents into audio. It provides a user-friendly graphical interface where users can upload PDF files, extract text, listen to narration and export audiobooks in MP3 format.

## Features
- Simple and user-friendly GUI
- PDF file upload
- Automatic text extraction and cleaning
- Empty PDF detection
- Text-to-speech conversion
- MP3 audiobook generation
- Offline voice playback
- Stop narration functionality
- Adjustable voice speed
- Adjustable voice volume

## Technologies Used
- Python
- Tkinter - Graphical User Interface
- PyMuPDF - PDF text extraction
- gTTS - MP3 audio generation
- pyttsx3 - Offline text-to-speech
- Threading - Background processing

## Installation

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

```bash
python main.py
```

## How to Use
1. Launch the application.
2. Click Upload PDF and select a PDF document.
3. View the extracted text.
4. Adjust voice speed and volume.
5. Click Play Voice to listen to the text.
6. Click Stop Voice to stop narration.
7. Click Generate Audiobook (MP3).
8. Select a location to save the audio file.

## Project Structure

```text
PDF_to_Audiobook_Converter/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── sample_pdfs/
├── audio_output/
└── screenshots/
```

## Limitations
- Internet connection is required for MP3 generation.
- Scanned PDFs without readable text are not supported.
- Speed and volume controls apply to offline narration only.

## Applications
- Educational learning
- Accessible reading
- Listening to study materials
- Converting digital books into audiobooks
- Multitasking while listening to documents

## Conclusion
This project demonstrates the practical implementation of Python, PDF processing, text-to-speech technology and GUI development. It makes reading digital documents more convenient by converting written content into audio.

## Author
Luziyan Shaikh
