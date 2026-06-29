from fastapi import FastAPI
app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    for book in books:
        if "quantity" not in book:
            continue
        if book["quantity"] < 0:
            continue
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    if len(low_stock_books) == 0:
        return {"message": "Không có sách nào sắp hết hàng","data": []}
    return {"message": "Danh sách sách sắp hết hàng","data": low_stock_books}
# phân tích:
# input bài này là danh sách các quyển sách bao gồm id title quantity
# output khi gọi api sẽ rả về một đối tượng JSON gồm thông báo mess và data nếu không có sẽ báo lỗi
# điều kiện để xác định sách sắp hết hàng là khi quantity <= 5
# đề xuất giải pháp em có 2 cách 1 là dùng for 2 là dùng List Comprehension
# for em sẽ duyệt qua từng quyển trong danh sách ưu điểm dễ đọc dễ thêm điều kiện và dễ debug
# sử dụng List Comprehension sẽ ngắn gọn hiệu quả nhưng khó mở rộng và khó dọc hơn khi có nhiều điều kiện nên em sẽ dùng vòng lặp for để làm phần này
# thiết kế các bước xử lý Khởi tạo ứng dụng FastAPI sau đó khai báo danh sách books, tạo endpoin , tạo danh sách kết quả, duyệt từng quyển sách trong books
# kiểm tra điều kiện quantity và in ra lỗi khi sai
