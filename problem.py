materials = [
    {"name": "sand", "quantity": 4, "unit": "tons", "threshold": 4},
    {"name": "cement", "quantity": 44, "unit": "bags", "threshold": 15},
    {"name": "steel", "quantity": 2, "unit": "tons", "threshold": 0.5},
    {"name": "paint", "quantity": 10, "unit": "buckets", "threshold": 15},
]

def inventory_report(materials):
    reports = []
    for material in materials:
        if material["quantity"] < material["threshold"]:
            reports.append(material["name"] + " : " + str(material["quantity"]) + " " +  material["unit"] + " - Urgent Reorder")
        elif material["quantity"] == material["threshold"]:
            reports.append(material["name"] + " : " +  str(material["quantity"]) + " " +  material["unit"] + " - Reorder soon")
        else:
            reports.append(material["name"] + " : " +  str(material["quantity"]) + " " + material["unit"] + " - Stock is fine")
    return reports

results = inventory_report(materials)
for r in results:
    print (r)

