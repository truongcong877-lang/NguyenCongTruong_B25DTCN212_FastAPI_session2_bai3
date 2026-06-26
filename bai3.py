'''
Phần 1:
1. input của bài toán là danh sách students
2. output là danh sách sinh viên đang học
3. điều kiện xác định sinh viên đanh học là status = active
4. các bước xử lý:
- tiếp nhận request
- tạo 1 danh sách rỗng đề chứa các sinh viên đang học
- duyệt qua danh sách
- kiểm tra điều kiện
- kiểm tra số lượng sinh viên trong danh sách
'''

from fastapi import FastAPI

app = FastAPI()

students = [
    {'id': 1, 'name': 'An', 'status': 'active'},
    {'id': 2, 'name': 'Binh', 'status': 'inactive'},
    {'id': 3, 'name': 'Cuong', 'status': 'active'},
    {'id': 4, 'name': 'Dung', 'status': 'pending'}
]

@app.get('/students/active')
def get_active_students():
    active_list = [student for student in students if student['status'] == 'active']

    if not active_list:
        return{
            'message': 'Không có sinh viên đang học',
            'date': []
        }
    
    return{
        'message': 'Danh sách sinh viên đang học',
        'date': active_list
    }