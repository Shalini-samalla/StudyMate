from transformers import pipeline

# Load a Q&A model
qa_pipeline = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2",  # Better clarity
)

def ask_llm(chunks, question):
    context = "\n".join(chunk["text"] if isinstance(chunk, dict) else chunk for chunk in chunks[:3])


    # Reformat the question to make the model explain slightly more
    prompt = f"Answer this in 2 to 4 clear lines:\n{question}"

    result = qa_pipeline(question=prompt, context=context)

    return result["answer"]
