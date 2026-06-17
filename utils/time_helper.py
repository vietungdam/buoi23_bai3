from datetime import datetime, timedelta

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id_input = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    for flight in flights:
        if flight['flight_id'] == flight_id_input:
            # Chuyển chuỗi thành datetime object
            depart_time_obj = datetime.strptime(flight['depart_time'], "%Y-%m-%d %H:%M:%S")
            # Cộng thêm phút bay
            eta = depart_time_obj + timedelta(minutes=flight['duration_min'])
            
            print(f"-> Chuyến bay {flight_id_input} cất cánh lúc: {flight['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
            return
            
    print("Lỗi: Không tìm thấy mã chuyến bay này trong hệ thống.")