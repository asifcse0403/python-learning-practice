raw_sales = [
    "TXN-401 | AGT-01 | 50000 | 10 | completed",
    "TXN-402 | AGT-02 | 25000.5 | 8 | completed",
    "TXN-403 | AGT-01 | BAD_AMT | 10 | completed",
    "TXN-404 | AGT-03 | 40000 | 12 | cancelled",
    "TXN-405 | AGT-02 | 10000 | 5 | completed",
    "TXN-406 | AGT-01 | 30000 | 60 | completed",
    "TXN-407 | Incomplete",
    "TXN-408 | AGT-03 | -1500 | 10 | completed",
]

def calculate_payouts(sales):
    summary = {
        "AGT-01" : {"COUNT" : 0, "TOTAL_COMMISSION" : 0.0, "TXN_IDS" : []},
        "AGT-02" : {"COUNT" : 0, "TOTAL_COMMISSION" : 0.0, "TXN_IDS" : []},
        "AGT-03" : {"COUNT" : 0, "TOTAL_COMMISSION" : 0.0, "TXN_IDS" : []}
    }
    skipped_ids = []

    for sale in sales:
        parts = sale.split("|")
        txn_id = parts[0].strip().upper()
        if len(parts) != 5:
            skipped_ids.append(txn_id)
            continue
        
        agent_id =parts[1].strip().upper()
        if agent_id not in summary:
            skipped_ids.append(txn_id)
            continue
        try:
            sale_amount = float(parts[2].strip())
            rate_percent = float(parts[3].strip())
        except (ValueError, IndexError, KeyError):
            skipped_ids.append(txn_id)
            continue
        status =  parts[4].strip().upper()
        if sale_amount <= 0 or rate_percent <= 0 or rate_percent > 50 or status != "COMPLETED":
            skipped_ids.append(txn_id)
            continue
        commission = round(sale_amount * (rate_percent / 100), 2)
        summary[agent_id]["COUNT"] += 1
        summary[agent_id]["TOTAL_COMMISSION"] = round(summary[agent_id]["TOTAL_COMMISSION"] + commission,2)
        summary[agent_id]["TXN_IDS"].append(txn_id)
    return summary, skipped_ids

agent_payouts = calculate_payouts(raw_sales)
print(f"Agent Payouts Summary : {len(agent_payouts[0])}")
print(f"AGT-01 : {agent_payouts[0]["AGT-01"]}")
print(f"AGT-02 : {agent_payouts[0]["AGT-02"]}")
print(f"AGT-03 : {agent_payouts[0]["AGT-03"]}")
print(f"Rejected Payouts Summary : {len(agent_payouts[1])}")
print(f"Rejected Payouts IDs : {agent_payouts[1]}")