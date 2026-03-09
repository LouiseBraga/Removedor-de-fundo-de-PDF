# PDF BG CLEANER

A lightweight Python-based desktop application designed to remove background images from PDF files. Perfect for saving printer ink and improving document readability for students and professionals.

## Features
- **Graphical User Interface (GUI):** Easy-to-use window built with Tkinter.
- **Batch Removal:** Automatically removes backgrounds from all pages in the document.
- **Privacy & Quality:** Processes files locally using PyMuPDF (no watermarks, no cloud uploads).
- **Ink Saver:** Ideal for printing RPG books, academic papers, and textured documents.

## Tech Stack
- **Language:** Python 3.14
- **Libraries:** - `PyMuPDF` (fitz) - For high-performance PDF manipulation.
  - `Tkinter` - For the native graphical interface.
- **Packaging:** `PyInstaller` - Compiled into a standalone `.exe`.

## How to Use

### For Users (Executable)
1. Navigate to the `dist/` folder.
2. Run `pdf_bg_cleaner.exe`.
3. Click on **Select PDF**, choose your file, and select where to save the cleaned version.

### For Developers (Source Code)
1. Clone the repository:
   ```bash
   git clone [https://github.com/seu-usuario/removedor-background-pdf.git](https://github.com/seu-usuario/removedor-background-pdf.git)