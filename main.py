from download_pdf import download_order_sheet_pdf
from fetch_pending_orders_list import fetch_pending_orders_list
from read_pdf import read_pdf
import pandas as pd

# if __name__ == "__main__":
#     fetch_pending_orders_list()

# orders_df = pd.read_excel("pending_orders_list.xlsx")
# for index, row in orders_df.iterrows():
#     frs = row["FRS"]
#     download_order_sheet_pdf("http://192.168.13.253/mymun/Work%20Order/combineSearchResult.php?Welcome=7&GetOrderNO=" + frs)

# pdf_content = read_pdf("order_sheets\Order_Sheet_2026_12347.pdf")
# print("\nPDF Content (list of pages):")
# print(pdf_content)
