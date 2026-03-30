def chunk_text(text, chunk_size=500):
    text = text.replace("\n", " ")
    
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i+chunk_size].strip()
        if len(chunk) > 50:  # avoid tiny chunks
            chunks.append(chunk)
    
    return chunks