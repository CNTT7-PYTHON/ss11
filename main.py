# products_id = (1, 2, 3, 4)
# products_id = ("P001", "P002", "P003", "P004")
# products_id = "P001", "P002", "P003", "P004"


# print(products_id[1])
# print(len(products_id))
# for i in range(len(products_id)):
#     print(products_id[i])
# for item in products_id:
#     print(item)
# products_id

# for index, value in enumerate(products_id):
#     print(value)

# print(users["name"])
# users["gender"] = False

# users["address"] = "Đồng Nai"
# users["phone"] = "090939233"
# users.update({"address": "Đồng Nai", "phone": "028329382"})

# users.pop("gender")
# del users["age"]

# print(users.get("address", "Không có"))
# print(users.get("gender", "Không có"))


# for key in users.keys():
#     print(key)

# for value in users.values():
#     print(value)

# for key, value in users.items():
#     print(key, value)

# users = {
#     "user01": { "name": "Quân", "age": 18},
#     "user02": { "name": "Như", "age": 18},
#     "user03": { "name": "Quyên", "age": 18},
#     "user04": { "name": "Hiền", "age": 18},
# }
# print(users["user03"]["name"])
# print(users.get("user02").get("name"))
# list_user = "U001", "U002", "U003", "U004"
# users = {
#     "list_user[0]": { "name": "Quân", "age": 18},
#     "list_user[1]": { "name": "Như", "age": 18},
#     "list_user[2]": { "name": "Quyên", "age": 18},
#     "list_user[3]": { "name": "Hiền", "age": 18},
# }

# key có những kiểu dữ liệu: string, int, tuple, bool, float
# value có kiểu dữ liệu: string, int, float, bool, list, tuple, dict, nonen function

# print(users["U004"]["name"])
# print(users["list_user[3]"]["name"])



# Yêu cầu 1: Tạo 1 mảng users. Lưu 5 user trong 1 mảng.
# Mỗi user tượng trưng cho 1 dict
# Hiển thị danh sách user ra màn hình - 
users = [
    {"name": "Minh Đặng" , "age": 17},
    {"name": "Xuân Tân" , "age": 17},
    {"name": "Quang Long" , "age": 17},
    {"name": "Ngọc Phúc" , "age": 17},
    {"name": "Minh Tuấn" , "age": 17}
]

for i in range(len(users)):
    print(f"Tên:{users[i]['name']:<10} | Tuổi: {users[i]['age']}")
