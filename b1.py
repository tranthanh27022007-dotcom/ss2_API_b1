from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Van B"},
    {"id": 3, "name": "Le Van C"}
]

@app.get("/students")
def get_students():
    return students

""" 
1. Lỗi:
- Endpoint đặt tên sai chuẩn REST: /getStudents
- Trả về kiểu string, không phải JSON.
- Dùng nối chuỗi để trả dữ liệu.

2. Nguyên nhân:
- FastAPI nên trả về dict hoặc list để tự chuyển thành JSON.
- HTTP Method (GET, POST, PUT, DELETE) đã thể hiện hành động nên không cần "get" trong URL.

3. Cách sửa:
- Đổi endpoint:
    /getStudents -> /students
- Trả về danh sách sinh viên dưới dạng list.

4. Kết quả:
- API trả về JSON Array chuẩn.
- Tuân thủ RESTful API.
- Dễ mở rộng và dễ xử lý ở Frontend.
 """