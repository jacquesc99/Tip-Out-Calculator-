def calculate_tipout(total_tips, num_servers, num_bussers, num_bartenders):

    # Kitchen gets 10%
    kitchen = total_tips * 0.10
    remaining = total_tips - kitchen

    # Only include roles that actually exist
    total_shares = num_servers

    if num_bussers > 0:
        total_shares += num_bussers * 0.5

    if num_bartenders > 0:
        total_shares += num_bartenders * 0.75

    # Prevent division by zero
    if total_shares == 0:
        return {"Error": "No staff to distribute tips to"}

    share_value = remaining / total_shares

    return {
        "Kitchen": round(kitchen, 2),
        "Each Server": round(share_value, 2),
        "Each Busser": round(share_value * 0.5, 2) if num_bussers > 0 else 0,
        "Each Bartender": round(share_value * 0.75, 2) if num_bartenders > 0 else 0
    }


# Inputs
tips = float(input("Total tips: $ "))
servers = int(input("Number of servers: "))
bussers = int(input("Number of bussers: "))
bartenders = int(input("Number of bartenders: "))

result = calculate_tipout(tips, servers, bussers, bartenders)

print("\nTip Out Breakdown")
print("-" * 25)

for role, amount in result.items():
    print(f"{role}: ${amount}")