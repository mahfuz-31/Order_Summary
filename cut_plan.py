from http.client import CONTINUE

import pandas as pd
from openpyxl import load_workbook

orders_df = pd.read_excel("pending_orders_list.xlsx")
planning_order_sum = pd.read_csv("Planning Order Summary Report.csv")
result_columns = [
  "Buyer",
  "FRS",
  "Order Recieve Date",
  "Shipment Date",
  "Lead Time",
  "Order Qty",
  "F. F. Qty",
  "Merge Dummy",
  "Knitting Dummy",
  "Advance Yarn",
  "Yarn Dyed",
  "AOP",
  "Embroidary",
  "Print",
  "Wash",
  "Dying Start Date",
  "Dying End Date",
  "AOP Start Date",
  "AOP End Date",
]

wb_cut_plan = load_workbook("cut_plan_template.xlsx")
ws = wb_cut_plan.active

# Write result_columns to the first row (title bar) of the worksheet
for col_idx, col_name in enumerate(result_columns, start=1):
    ws.cell(row=1, column=col_idx, value=col_name)

for index, row in orders_df.iterrows():
  frs = row["FRS"]
  ws[f'A{index + 2}'] = row['Buyer']
  ws[f'B{index + 2}'] = frs
  ws[f'C{index + 2}'] = row['OPD']
  ws[f'D{index + 2}'] = row['Ship Date']
  ws[f'E{index + 2}'] = f"=D{index + 2}-C{index + 2}"
  ws[f'F{index + 2}'] = row['Order Qty']
  ws[f'G{index + 2}'] = row['Fin Qty']
  for plan_idx, plansumm_row in planning_order_sum.iterrows():
    if plansumm_row["Fabric Req. No"] != frs:
      CONTINUE
    if pd.notna(plansumm_row["Embroidery Process"]) and str(plansumm_row["Embroidery Process"]).strip() != "":
      ws[f'M{index + 2}'] = 1
    else:
      ws[f'M{index + 2}'] = 0
    if pd.notna(plansumm_row["Printing Process"]) and str(plansumm_row["Printing Process"]).strip() != "":
      ws[f'N{index + 2}'] = 1
    else:
      ws[f'N{index + 2}'] = 0
    if pd.notna(plansumm_row["Wet Process"]) and str(plansumm_row["Wet Process"]).strip() != "":
      ws[f'O{index + 2}'] = 1
    else:
      ws[f'O{index + 2}'] = 0
wb_cut_plan.save("cut_plan_template.xlsx")
