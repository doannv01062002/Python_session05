import csv

def process_students():
    input_file = 'students.csv'
    output_file = 'high_grade_students.csv'
    
    high_grade_students = []
    
    try:
        with open(input_file, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader) 
            
            for row in reader:
                if row:
                    name = row[0]
                    age = int(row[1])
                    grade = float(row[2])
                    
                    if grade >= 7:
                        print(f"Student: {name}, Grade: {grade}")
                        high_grade_students.append(row)
                        
        with open(output_file, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(high_grade_students)
            
    except FileNotFoundError:
        print(f"File {input_file} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    process_students()
