from utils.pdf_loader import load_pdf

docs = load_pdf("D:\\NPTEL RL\\A3.pdf")

print(f"Total pages: {len(docs)}")
print("\nFirst page:\n")
print(docs[0].page_content[:500])