number_of_branch = int(input("Nhập số lượng chi nhánh: "))
if (number_of_branch <= 0):
    print("Số lượng chi nhánh không phù hợp!")
else:
    for i in range(number_of_branch):
        print(f"Chi nhánh {i+1}:")
        for j in range(2):
            while True:
                number_of_students = int(input(f"Nhập số lượng học viên của lớp {j+1}: "))
                if number_of_students < 0:
                    print("Số lượng học sinh không phù hợp.Vui lòng nhập lại!")
                    continue
                if number_of_students == 0:
                    print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                    break
                if number_of_students >= 20:
                    status = "Lớp học ổn định"
                else: 
                    status = "Lớp cần được nhắc nhở theo dõi"
                print(f"""
Chi nhánh {i+1} - Lớp {j+1}: {status}
""")
                break
            

            

        