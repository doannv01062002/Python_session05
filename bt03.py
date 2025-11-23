import json

def process_user_data():
    file_path = 'user_data.json'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        found = False
        for user in data:
            if user.get('id') == 3:
                print(f"Name: {user.get('name')}, Age: {user.get('age')}")
                found = True
                break
        
        if not found:
            print("User with id 3 not found.")
            
        new_user = {
            "id": 4,
            "name": "David",
            "age": 28
        }
        
        data.append(new_user)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
            
    except FileNotFoundError:
        print(f"File {file_path} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    process_user_data()
