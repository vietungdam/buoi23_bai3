from core.logistics import display_logistics
from core.manager import add_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_log_folder

# Dữ liệu ban đầu
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        try:
            choice = input("Nhập lựa chọn của bạn: ").strip()
            # Bẫy lỗi nhập chữ hoặc ký tự lạ bằng ép kiểu int
            choice_int = int(choice)
            
            if choice_int == 1:
                display_logistics(flights)
            elif choice_int == 2:
                add_flight(flights)
            elif choice_int == 3:
                calculate_eta(flights)
            elif choice_int == 4:
                create_log_folder()
            elif choice_int == 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            else:
                print("Vui lòng nhập số từ 1 đến 5.")
                
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ từ 1-5.")

if __name__ == "__main__":
    main()