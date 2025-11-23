try:
    with open("session05/file.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print("=== NỘI DUNG FILE HIỆN TẠI ===")
        if content:
            print(content)
        else:
            print("File đang trống!")
except FileNotFoundError:
    print("File chưa tồn tại. Sẽ tạo file mới.")
    content = ""

print("\n=== NHẬP VÀN BẢN MỚI ===")
new_text = input("Nhập dòng văn bản muốn thêm vào file: ")

with open("session05/file.txt", "w", encoding="utf-8") as file:
    file.write(new_text + "\n")

print("\n✓ Đã ghi văn bản mới vào file!")
