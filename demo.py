import csv
import os

filename = 'example.csv'

data_to_write = [
    ['Name', 'Age', 'City', 'Occupation'],
    ['Alice', '30', 'New York', 'Engineer'],
    ['Bob', '25', 'Los Angeles', 'Designer'],
    ['Charlie', '35', 'Chicago', 'Teacher'],
    ['David', '40', 'Houston', 'Doctor']
]

print(f"Demo: Writing to {filename}")

try:
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        writer.writerows(data_to_write)
                
    print(f"Successfully wrote {len(data_to_write)} rows to '{filename}'.")
except IOError as e:
    print(f"Error writing to file: {e}")
# Clean up (Optional: remove the file after demo)
# os.remove(filename)
