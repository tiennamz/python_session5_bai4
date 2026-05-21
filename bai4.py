'''
- input: 
    num_of_branch (int)
    num_of_stu (int)
- output: đánh giá hc cảnh báo
BẮT ĐẦU CHƯƠNG TRÌNH

    NHẬP so_chi_nhanh (Số lượng chi nhánh)
    
    // Vòng lặp ngoài: Duyệt qua từng chi nhánh
    VÒNG LẶP chi_nhanh TỪ 1 ĐẾN so_chi_nhanh:
        IN "Chi nhánh " + chi_nhanh + ":"
        
        // Vòng lặp trong: Duyệt qua 2 lớp học của chi nhánh hiện tại
        VÒNG LẶP lop TỪ 1 ĐẾN 2:
            
            // Xử lý Bẫy 1: Yêu cầu nhập lại liên tục cho đến khi hợp lệ
            VÒNG LẶP LIÊN TỤC (while True):
                NHẬP so_hoc_vien cho lớp hiện tại
                NẾU so_hoc_vien < 0 THÌ
                    IN "Số học viên không hợp lệ. Vui lòng nhập lại."
                NGƯỢC LẠI:
                    THOÁT VÒNG LẶP (break) // Thoát vòng lặp nhập dữ liệu vì số đã >= 0
            
            // Đánh giá trạng thái và Xử lý Bẫy 2
            NẾU so_hoc_vien == 0 THÌ
                IN "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            NGƯỢC LẠI NẾU so_hoc_vien >= 20 THÌ
                IN "Chi nhánh " + chi_nhanh + " - Lớp " + lop + ": Lớp học ổn định"
            NGƯỢC LẠI THÌ  // Các trường hợp còn lại (từ 1 đến 19)
                IN "Chi nhánh " + chi_nhanh + " - Lớp " + lop + ": Lớp cần được nhắc nhở theo dõi"

KẾT THÚC CHƯƠNG TRÌNH
'''
num_of_branch = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, num_of_branch + 1):
    print(f"Chi nhánh {branch}: ")
    for i in range(1, 3):
        while True:        
            num_of_stu = int(input(f"Nhập số học viên đi học của lớp {i}: "))
            if num_of_stu < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            elif num_of_stu >= 0:
                break
        if num_of_stu >= 20:
            print(f"Chi nhánh {branch} - Lớp {i}: Lớp học ổn định")
        elif num_of_stu == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        else:
            print(f"Chi nhánh {branch} - Lớp {i}: Lớp cần được nhắc nhở theo dõi")






