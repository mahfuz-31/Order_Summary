import pandas as pd
import requests as rq
from bs4 import BeautifulSoup as bs

file_path = "GE.html"

with open(file_path, "r", encoding="utf-8") as file:
  html_file = file.read()
html_content = bs(html_file, "html.parser")
rows = []
for row in html_content.find_all('tr'):
  row_data = [cell.get_text(strip=True) for cell in row.find_all('td')]
  rows.append(row_data)
# Remove the first element from the rows array
if rows:  # Check if rows is not empty to avoid IndexError
  rows.pop(0)
  idx = 0
  no_of_orders = len(rows)
  frs = ""
  rows.pop(-1)
columns = ["FRS", "Buyer", "OPD", "Ship Date", "Order Qty", "Fin Qty", "Merchant", "Tracking"]
final = pd.DataFrame(columns=columns)
idx = 0
final_idx = 0
for row in rows:
  print("Process Completed: ", int(((idx + 1) / no_of_orders) * 100), '%')
  if row[-7] == "":
    frs = row[3]
    if "dummy" in frs:
      continue
    plan_search_url = 'http://192.168.1.150/MIS365/PHPReports/dbl/view.php?page=Order_wise_plan_unit_Report_Result&m=Tracking%20No%20Wise%20Details%20Info&w=890&FRSNo=' + frs
    response = rq.get(plan_search_url)
    html_content = bs(response.content, 'html.parser')
    for plan_row in html_content.find_all('tr'):
      plan_row_data = [cell.get_text(strip=True) for cell in plan_row.find_all('td')]
      if len(plan_row_data) == 10 and plan_row_data[0] != 'Sl No.':
        if "JFL" in plan_row_data[9]:
          final.loc[final_idx, "FRS"] = row[3]
          final.loc[final_idx, "Buyer"] = row[2]
          final.loc[final_idx, "OPD"] = row[8]
          final.loc[final_idx, "Ship Date"] = row[9]
          final.loc[final_idx, "Order Qty"] = row[17]
          final.loc[final_idx, "Fin Qty"] = row[19]
          final.loc[final_idx, "Merchant"] = row[11]
          final.loc[final_idx, "Tracking"] = row[7]
          final_idx += 1
        break
  idx += 1
# Optional: Save the DataFrame to a CSV file for later use
final.to_excel("processed_orders.xlsx", index=False)



