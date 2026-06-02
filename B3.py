"""
INPUT:
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
OUTPUT:
THỰC HIỆN CÁC CHỨC NĂNG 
1 THỰC HIỆN CHỨC HIỂN THỊ DANH SACH HỌC VIÊN
2 THỰC HIỆN CHỨC NĂNG THÊM MÓI
3 THỰC HIỆN CHỨC NĂNG CẬP NHẬT
4 THỰC HIỆN CHỨC NĂNG ĐÁNH GIÁ HỌC LỰC
5 THOÁT CHƯƠNG TRÌNH
"""
students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"



def display_students(student_list):
    print()
    if not student_list:
        print('Danh sách học viên hiện đang trống.')
    else:
        print('--- Danh sách học viên ---')
        print('--------------------------------------------')
        for i, item in enumerate(student_list, start=1):
            print(f"{i}. Mã: {item['student_id']:<7} | Tên: {item['name']:<20} | Toán: {item['math_score']:<5} | Anh: {item['english_score']:<5}")

def add_student(student_list):

    print("--- Thêm học viên mới ---")
    
    student_id = input("Mã Học Viên: ").strip().upper()
    
    name = input("Tên Học viên: ").strip().title()
    
    while True:
        math_input = input("Nhập Điểm Toán: ")
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
        
    while True:
        english_input = input("Nhập Điểm Anh: ")
        if validate_score(english_input):
            english_score = float(english_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
        
    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("\n\"Thêm học viên thành công!\"")

def update_score(student_list):
    print("--- Cập nhật điểm thi ---")
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    index = find_student_by_id(student_list, student_id)
    
    if index != -1:
        print(f"Tìm thấy học viên: {student_list[index]['name']}")
        
        while True:
            math_input = input("Nhập điểm Toán mới: ")
            if validate_score(math_input):
                student_list[index]['math_score'] = float(math_input)
                break
            print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
            
        while True:
            english_input = input("Nhập điểm Anh mới: ")
            if validate_score(english_input):
                student_list[index]['english_score'] = float(english_input)
                break
            print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
            
        print("Cập nhật điểm thành công!")
    else:
        print(f"\n[Không tìm thấy học viên mang mã [{student_id}]!\n")

def evaluate_students(student_list):
    print("--- Đánh giá học lực toàn bộ học viên ---")
    if not student_list:
        print("Danh sách trống, không thể đánh giá.")
        return
        
    for student in student_list:
        avg_score = (student['math_score'] + student['english_score']) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg_score:.2f} | Xếp loại: {rank}")


def main():
    option = ''
    while option != '5':
        print()
        print('===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====')
        print(' 1. Hiển thị danh sách học viên')
        print(' 2. Thêm học viên mới')
        print(' 3. Cập nhật điểm thi theo mã học viên')
        print(' 4. Đánh giá học lực của toàn bộ học viên')
        print(' 5. Thoát chương trình\n')

        option = input('Nhập vào lựa chọn của bạn(1-5): ').strip()

        match option:
            case '1':
                display_students(students)
            case '2':
                print()
                add_student(students)
            case '3':
                print()
                update_score(students)
            case '4':
                print()
                evaluate_students(students)
            case '5':
                print()
                print('\n[cảm ơn bạn đã sử dụng hệ thống!\n')
            case _:
                print('\nLựa chọn của bạn không hợp lệ, vui lòng nhập lại!\n')

main()