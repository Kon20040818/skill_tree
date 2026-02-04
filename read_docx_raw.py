
import sys
import zipfile
import re

def read_docx_raw(file_path):
    try:
        with zipfile.ZipFile(file_path, 'r') as z:
            xml_content = z.read('word/document.xml').decode('utf-8')
            # detailed regex to find text inside <w:t> tags
            text_parts = re.findall(r'<w:t[^>]*>(.*?)</w:t>', xml_content)
            return '\n'.join(text_parts)
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_docx_raw.py <file_path>")
    else:
        file_path = sys.argv[1]
        print(read_docx_raw(file_path))
