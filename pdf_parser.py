import fitz  # PyMuPDF

def extract_chunks(files):
    all_chunks = []
    for file in files:
        text = ""
        with fitz.open(stream=file.read(), filetype="pdf") as doc:
            for page in doc:
                text += page.get_text()
        words = text.split()
        for i in range(0, len(words), 400):  # 500 words with 100 overlap
            chunk = " ".join(words[i:i + 500])
            all_chunks.append({'text': chunk})
    return all_chunks
