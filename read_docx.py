
import sys
from docx import Document

def read_docx(file_path):
    try:
        doc = Document(file_path)
        full_text = []
        
        # Paragraphs
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
        
        # Tables
        for table in doc.tables:
            for row in table.rows:
                row_text = []
                for cell in row.cells:
                    for para in cell.paragraphs:
                         if para.text.strip():
                            row_text.append(para.text)
                if row_text:
                    full_text.append(" | ".join(row_text))
                    
        return '\n'.join(full_text)
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_docx.py <file_path>")
    else:
        file_path = sys.argv[1]
        print(read_docx(file_path))
