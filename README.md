# PDF Merger using Python

A simple Python project that allows users to merge multiple PDF files into a single PDF document. Users can specify the number of PDF files and provide their file paths through the command line.

## Features
- Merge multiple PDF files into one document.
- Accept user input for the number of PDF files.
- Specify PDF file paths dynamically.
- Generate a single merged PDF output.

## Technologies Used
- Python
- PyPDF

## Installation

Install the required library:

```bash
pip install pypdf
```

## How to Run

1. Clone this repository:
   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory.

3. Run the Python script:
   ```bash
   python Main.py
   ```

4. Enter the number of PDF files you want to merge.
5. Provide the file paths when prompted.
6. Enter the desired output filename if supported by your script.

## Example

```text
Enter the number of PDF files to merge: 2
Enter the path/name for PDF file 1: file1.pdf
Enter the path/name for PDF file 2: file2.pdf
```

**Output:** A single PDF containing the merged documents.

## Learning Outcome
This project demonstrates Python file handling, user input, loops, and working with PDF documents using an external library.
