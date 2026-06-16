import os
import re
import requests
from urllib.parse import urlparse, urljoin, parse_qs
from bs4 import BeautifulSoup

def download_order_sheet_pdf(page_url, output_dir=None):
    """
    Given a webpage URL, finds the "Click to View Order Sheet" button,
    extracts the PDF link, and downloads the PDF to the specified output directory.
    """
    print(f"Fetching main webpage: {page_url}")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(page_url, headers=headers)
        response.raise_for_status()
    except Exception as e:
        print(f"Error fetching the webpage: {e}")
        return None

    # Parse HTML and find the "Click to View Order Sheet" link
    soup = BeautifulSoup(response.text, 'html.parser')
    pdf_href = None
    for link in soup.find_all('a'):
        link_text = link.get_text(strip=True).lower()
        if 'click to view' in link_text and 'order sheet' in link_text:
            pdf_href = link.get('href')
            break

    if not pdf_href:
        print("Error: Could not find 'Click to View Order Sheet' link on the page.")
        return None

    # Resolve relative URL to absolute URL if necessary
    pdf_url = urljoin(page_url, pdf_href)
    print(f"Found PDF URL: {pdf_url}")

    # Determine the output filename based on the order number (e.g. 2026/6573)
    parsed_url = urlparse(page_url)
    query_params = parse_qs(parsed_url.query)
    order_no = query_params.get('GetOrderNO', [None])[0]
    
    if order_no:
        # Sanitize order number (e.g., replace '/' or other forbidden characters with '_')
        sanitized_order_no = re.sub(r'[\\/*?:"<>|]', '_', order_no)
        filename = f"Order_Sheet_{sanitized_order_no}.pdf"
    else:
        parsed_pdf_url = urlparse(pdf_url)
        pdf_query_params = parse_qs(parsed_pdf_url.query)
        head_id = pdf_query_params.get('headID', [None])[0]
        if head_id:
            filename = f"Order_Sheet_ID_{head_id}.pdf"
        else:
            filename = "Order_Sheet.pdf"

    if output_dir is None:
        # Save in the same directory as this script
        output_dir = os.path.dirname(os.path.abspath(__file__))
    
    output_path = os.path.join(output_dir, filename)
    print(f"Downloading PDF to: {output_path}")

    # Download and save the PDF
    try:
        os.makedirs(output_dir, exist_ok=True)
        pdf_response = requests.get(pdf_url, headers=headers, stream=True)
        pdf_response.raise_for_status()
        
        # Verify if content type indicates a PDF
        content_type = pdf_response.headers.get('Content-Type', '')
        if 'pdf' not in content_type.lower():
            print(f"Warning: Server response content-type is '{content_type}' (expected a PDF).")

        with open(output_path, 'wb') as f:
            for chunk in pdf_response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        
        print(f"Success! PDF downloaded and saved successfully to: {output_path}")
        return output_path
    except Exception as e:
        print(f"Error downloading the PDF: {e}")
        return None

if __name__ == '__main__':
    url = 'http://192.168.13.253/mymun/Work%20Order/combineSearchResult.php?Welcome=7&GetOrderNO=2026/6573'
    # Alternate sample:
    # url = 'http://192.168.13.253/mymun/Work%20Order/combineSearchResult.php?Welcome=7&GetOrderNO=2026/11737'
    
    download_order_sheet_pdf(url)
