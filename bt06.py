import json

def update_inventory():
    file_path = 'inventory.json'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            inventory = json.load(f)
            
        new_product = {
            "product_id": 101,
            "name": "Laptop",
            "quantity": 10,
            "price": 1500.00
        }
        
        inventory.append(new_product)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(inventory, f, indent=4)
            
    except FileNotFoundError:
        print(f"File {file_path} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    update_inventory()
