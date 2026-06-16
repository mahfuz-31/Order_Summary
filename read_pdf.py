import os
from pypdf import PdfReader

def read_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        print(f"Error: The file {pdf_path} does not exist.")
        return
    result = []
    print(f"Reading PDF file: {pdf_path}")
    try:
        reader = PdfReader(pdf_path)
        
        # Display metadata
        info = reader.metadata
        print("\n--- Metadata ---")
        if info:
            for key, value in info.items():
                print(f"{key}: {value}")
        else:
            print("No metadata found.")
            
        print(f"\nTotal Pages: {len(reader.pages)}")
        
        # Extract and print text page by page
        for i, page in enumerate(reader.pages):
            print(f"\n--- Page {i + 1} ---")
            text = page.extract_text()
            if text:
                result.append(text)
            else:
                print("[No readable text found on this page]")
        return result  
    except Exception as e:
        print(f"An error occurred while reading the PDF: {e}")

if __name__ == "__main__":
    # Get the directory of the current script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_file_path = os.path.join(current_dir, "BulkReport.pdf")
    read_pdf(pdf_file_path)

