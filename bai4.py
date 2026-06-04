patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def display_records(records):
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for i in records:
        print(f"{records.index(i)+1}. [{i.split("-")[0]}] {i.split("-")[1]}     | Năm sinh: {i.split("-")[2]} | Chẩn đoán: {i.split("-")[3]}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    while True:
        found = False
        new_id = input("Nhập mã bệnh nhân: ").strip().upper()
        if new_id == "":
            print("Mã bệnh nhân không được trống")
        else:
            for i in records:
                if new_id == i.split("-")[0]:
                    found =True
                    print("Mã bệnh nhân đã tồn tại!")
            if not found:
                break
    while True:
        new_name = input("Nhập tên bệnh nhân: ").strip().title()
        if new_name == "":
            print("Tên không được để trống")
        else:
            new_name = new_name.replace("-"," ")
            break
    while True:
        new_born = input("Nhập năm sinh: ").strip()
        if new_born == "":
            print("Năm sinh không được để trống")
        elif not new_born.isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        else:
            born = int(new_born)
            if born  <= 1800 or born > 2026:
                print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            else:
                break
    while True:
        new_predict = input("Nhập chẩn đoán: ").strip().title()
        if new_predict == "":
            print("Chẩn đoán không được rỗng")
        else:
            new_predict = new_predict.replace("-"," ")
            break
    records.append(f"{new_id}-{new_name}-{born}-{new_predict}")
    print("Thêm hồ sơ bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:\n"
          f"{records[-1]}"
          )

def update_diagnosis(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    while True:
        found = False
        new_id = input("Nhập mã bệnh nhân: ").strip().upper()
        if new_id == "":
            print("Mã bệnh nhân không được trống")
        else:
            for i in records:
                if new_id == i.split("-")[0]:
                    found =True
                    print(f"Tìm thấy bệnh nhân: {i.split("-")[1]}\n"
                        f"Chẩn đoán hiện tại: {i.split("-")[3]}"
                        )           
                    while True:
                        new_predict = input("Nhập chẩn đoán mới: ").strip().title()
                        if new_predict == "":
                            print("Chẩn đoán không được rỗng")
                        else:
                            new_predict = new_predict.replace("-"," ")
                            parts = i.split("-")
                            parts[3] = new_predict
                            new_record = f"{parts[0]}-{parts[1]}-{parts[2]}-{parts[3]}"
                            index_of_record = records.index(i)
                            records[index_of_record] = new_record
                            print("Cập nhật chẩn đoán thành công!")
                            print("Dữ liệu mới được lưu:\n"
                                f"{records[index_of_record]}"
                                )
                            break
            if not found:
                print("Mã bệnh nhân không tồn tại!")
            else:
                break
def generate_age_report(records):
    child_count = 0
    adult_count = 0
    old_count = 0
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    for i in records:
        if 2026-int(i.split("-")[2]) < 16:
            child_count+=1
        elif 2026-int(i.split("-")[2]) >= 16 and 2026-int(i.split("-")[2]) <=60:
            adult_count+=1
        elif 2026-int(i.split("-")[2]) > 60:
            old_count+=1
    print(f"Trẻ em: {child_count} bệnh nhân\n"
          f"Trưởng thành: {adult_count} bệnh nhân\n"
          f"Người cao tuổi: {old_count} bệnh nhân\n"
          "--------------------------------------"
          )
while True:
    check_decison = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5):  """).strip()
    if check_decison == "":
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
    elif not check_decison.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
    else:
        decision = int(check_decison)
        match decision:
            case 1:
                if len(patient_records) <=0:
                    print("Hệ thống hiện chưa có hồ sơ nào.")
                else:
                    display_records(patient_records)
            case 2:
                add_patient(patient_records)
            case 3:
                update_diagnosis(patient_records)
            case 4:
                generate_age_report(patient_records)
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


'''
    Cách giải quyết các vấn để được đưa ra
    Bẫy 1 — Nhập năm sinh không hợp lệ (Chức năng 2): Năm sinh phải là số (dùng .isdigit()), không được chứa chữ cái, và phải nằm trong khoảng từ 1900 đến năm hiện tại. Nếu sai, báo lỗi "Năm sinh không hợp lệ, vui lòng nhập lại!".
    sử dụng if-else kết hợp với isdigit để kiểm tra xem dữ liệu đưa vào có phải là số hay không và đồng thời isdigit cũng giúp validate được luôn việc nhập chữ, thêm điều kiện so sánh năm trong cả if-else
    Bẫy 2 — Trùng mã bệnh nhân (Chức năng 2): Trước khi thêm mới, phải kiểm tra xem chuỗi có bắt đầu bằng Mã BN vừa nhập hay không (gợi ý dùng .startswith()). Nếu trùng, báo lỗi "Mã bệnh nhân đã tồn tại!".
    sử dụng vòng lặp for để duyệt qua list và if-else để so sánh dữ liệu nhập vào với id đã có sẵn trong list
    
    Bẫy 3 — Mã bệnh nhân không tồn tại (Chức năng 3): Nếu nhập mã BN999 để sửa mà không tìm thấy, hệ thống phải in ra "Không tìm thấy bệnh nhân mang mã BN999!".
    tương tự bẫy 2, thay vì tìm trùng lặp, sẽ tìm bệnh nhan không có bằng if-else và vonghf lặp for 
    '''