store = []

def add_chunks(chunks, embed_fn):
    for chunk in chunks:
        embedding = embed_fn(chunk)

        store.append({
            "text": chunk,
            "embedding": embedding
        })