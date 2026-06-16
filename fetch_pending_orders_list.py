import pandas as pd
import requests as rq
from bs4 import BeautifulSoup as bs
import os
from datetime import datetime

def fetch_pending_orders_list():
    columns = ["FRS", "Buyer", "OPD", "Ship Date", "Order Qty", "Fin Qty", "Merchant", "Tracking"]
    final = pd.DataFrame(columns=columns)
    final_idx = 0

    html_files = [f for f in os.listdir('.') if f.endswith('.html')]

    for file_path in html_files:
        print(f"Processing file: {file_path}")
        
        with open(file_path, "r", encoding="utf-8") as file:
            html_file = file.read()
        html_content = bs(html_file, "html.parser")
        rows = []
        for row in html_content.find_all('tr'):
            row_data = [cell.get_text(strip=True) for cell in row.find_all('td')]
            rows.append(row_data)
        
        if rows:
            rows.pop(0)
            no_of_orders = len(rows)
            frs = ""
            if rows:
                rows.pop(-1)
            
            idx = 0
            for row in rows:
                print(f"Process Completed: {int(((idx + 1) / no_of_orders) * 100)}%")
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
                                # Format Ship Date from "25 Jul 2026" to "25-Jul-26"
                                try:
                                    ship_date = datetime.strptime(row[9], "%d %b %Y")
                                    final.loc[final_idx, "Ship Date"] = ship_date.strftime("%d-%b-%y")
                                except (ValueError, IndexError):
                                    final.loc[final_idx, "Ship Date"] = row[9]
                                # Format numeric columns to int (removing fractional part)
                                try:
                                    final.loc[final_idx, "Order Qty"] = int(float(row[17]))
                                except (ValueError, IndexError):
                                    final.loc[final_idx, "Order Qty"] = row[17]
                                try:
                                    final.loc[final_idx, "Fin Qty"] = int(float(row[19]))
                                except (ValueError, IndexError):
                                    final.loc[final_idx, "Fin Qty"] = row[19]
                                try:
                                    final.loc[final_idx, "Tracking"] = int(float(row[7]))
                                except (ValueError, IndexError):
                                    final.loc[final_idx, "Tracking"] = row[7]
                                final.loc[final_idx, "Merchant"] = row[11]
                                final_idx += 1
                            break
                idx += 1

    final.to_excel("pending_orders_list.xlsx", index=False)

if __name__ == "__main__":
    fetch_pending_orders_list()



