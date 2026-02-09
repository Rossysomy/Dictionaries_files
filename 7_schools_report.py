'''
Process the JSON file named school_data.json. Display only those schools 
that are part of the ACC, Big 12, Big Ten and SEC divisons.

Copy that info here:



"NCAA/NAIA conference number football (IC2020)","372","American Athletic Conference"
"NCAA/NAIA conference number football (IC2020)","108","Big Twelve Conference"
"NCAA/NAIA conference number football (IC2020)","107","Big Ten Conference"
"NCAA/NAIA conference number football (IC2020)","130","Southeastern Conference"


Display report for all universities that have a graduation rate for Women over 75%
Display report for all universities that have a total price for in-state students living off campus over $60,000


'''

import json

# ----- Load JSON file -----
with open("school_data.json", "r") as file:
    schools = json.load(file)

# Conference codes we want
TARGET_CODES = {372, 108, 107, 130}

# ----- Filter schools by conference -----
target_schools = []

for school in schools:
    conf_code = school.get("NCAA", {}).get(
        "NAIA conference number football (IC2020)", 0
    )
    if conf_code in TARGET_CODES:
        target_schools.append(school)

# =========================================================
# Report 1 — Graduation rate for women > 75%
# =========================================================
print("\nUniversities with Women Graduation Rate > 75%\n")

for school in target_schools:
    grad_rate = school.get("Graduation rate  women (DRVGR2020)")

    if isinstance(grad_rate, (int, float)) and grad_rate > 75:
        print(f"University: {school['instnm']}")
        print(f"Graduation Rate for Women: {grad_rate}%\n")

# =========================================================
# Report 2 — In-state off-campus price > $60,000
# =========================================================
print("\nUniversities with In-State Off-Campus Price > $60,000\n")

for school in target_schools:
    price = school.get(
        "Total price for in-state students living off campus (not with family)  2020-21 (DRVIC2020)"
    )

    if isinstance(price, (int, float)) and price > 60000:
        print(f"University: {school['instnm']}")
        print(f"Total Price (In-State Off-Campus): ${price:,.2f}\n")
