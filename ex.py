print("hello world")

text = "  Hello Python "

# 1. Loại bỏ khoảng trắng dư thừa
print("strip():", text.strip())

# 2. Chuyển hết sang chữ thường
print("lower():", text.lower())

# 3. Chuyển hết sang chữ hoa
print("upper():", text.upper())

# 4. Viết hoa chữ cái đầu tiên của chuỗi
print("capitalize():", text.capitalize())

# 5. Viết hoa chữ cái đầu tiên của mỗi từ
print("title():", text.title())

# 6. Thay thế từ
print("replace():", text.replace("Python", "Java"))

# 7. Tách chuỗi thành danh sách
print("split():", text.split())

# 8. Kiểm tra bắt đầu bằng "Hello"
print("startswith('Hello'):", text.strip().startswith("Hello"))

# 9. Kiểm tra kết thúc bằng "Programming"
print("endswith('Programming'):", text.strip().endswith("Programming"))

# 10. Tìm vị trí xuất hiện đầu tiên của "Python"
print("find('Python'):", text.find("Python"))

# 11. Đếm số lần xuất hiện của ký tự 'o'
print("count('o'):", text.count("o"))

# 12. Nối chuỗi bằng join
words = ["I", "kinda like", "Python"]
print("join():", " ".join(words))
