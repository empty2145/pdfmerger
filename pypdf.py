import PyPDF2
import sys
import os

merger = PyPDF.PdfFileMerger()

for file in os.listdir(os.curdir):
    if file.endswith(".pdf"):
        merger.append(file)
    merger.write("merged.pdf")