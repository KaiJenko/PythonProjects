from pprint import pprint


def multiple_reconcile_inventory(*sources):

    master_dict = {}
    keys = []

    for source in sources:

        for record in source:

            product_id = record.get("product_id")

            if product_id not in master_dict:
                master_dict[product_id] = {}


            for key, value in record.items():

                if key not in keys:
                    keys.append(key)

                if key == "product_id":
                    continue

                master_dict[product_id].update({key:value})

    pprint(master_dict, sort_dicts=False)


    # merged_dict = {}
    # invalid_dict = {}
    # inventory_lookup = []
    # scanner_lookup = []
    # discrepancy = False
    #
    # for record in scanned_products:
    #     scanner_lookup.append(record["product_id"])
    #
    # for record in inventory:
    #     inventory_lookup.append(record["product_id"])
    #
    #
    # for record in inventory:
    #     product_id = record.get("product_id")
    #
    #     if product_id in scanner_lookup:
    #
    #         if product_id is None:
    #             pass
    #
    #         name = record.get("name")
    #         if name is None:
    #             name = "unknown"
    #
    #         quantity = record.get("quantity")
    #         if quantity is None:
    #             quantity = 0
    #
    #         merged_dict[product_id] = {
    #             "name": name,
    #             "registered_quantity": quantity
    #         }
    #
    #     else:
    #         merged_dict[record["product_id"]]["scanned_quantity"] = 0
    #         merged_dict[record["product_id"]]["difference"] = quantity
    #         merged_dict[record["product_id"]]["discrepancy"] = discrepancy
    #
    # for record in scanned_products:
    #
    #     if record["product_id"] not in merged_dict:
    #         continue
    #
    #     scan_quant = record.get("scanned_quantity")
    #     if scan_quant is None:
    #         scan_quant = 0
    #
    #     diff = merged_dict[record["product_id"]]["registered_quantity"] - scan_quant
    #     if not diff == 0:
    #         discrepancy = True
    #
    #     merged_dict[record["product_id"]]["scanned_quantity"] = scan_quant
    #     merged_dict[record["product_id"]]["difference"] = diff
    #     merged_dict[record["product_id"]]["discrepancy"] = discrepancy
    #     discrepancy = False
    #
    # pprint(merged_dict, sort_dicts = False)


inventory = [
    {"product_id": "P001", "name": "Laptop", "quantity": 50},
    {"product_id": "P002", "name": "Keyboard"},
    {"product_id": "P003", "name": None, "quantity": 80},
    {"product_id": "P004", "quantity": 40},
    {"product_id": "P005", "name": "Headset", "quantity": 25}
]

scanned_products = [
    {"product_id": "P001", "scanned_quantity": 48},
    {"product_id": "P002", "scanned_quantity": 120},
    {"product_id": "P003", "scanned_quantity": 75},
    {"product_id": "P004", "scanned_quantity": 40},
    {"product_id": "P006", "scanned_quantity": 25}
]

robot_status = [
    {"product_id": "P001", "status": "moving"},
    {"product_id": "P006", "status": "idle"}
]

battery_data = [
    {"product_id": "P001", "battery": 85},
    {"product_id": "P002", "battery": 42}
]

location_data = [
    {"product_id": "P001", "location": "Warehouse A"},
    {"product_id": "P007", "location": "Warehouse B"}
]

print(reconcile_inventory(inventory, scanned_products, robot_status, battery_data, location_data))