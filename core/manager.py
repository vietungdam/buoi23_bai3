from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    cleaned_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight['flight_id'] == cleaned_id:
            return True
    return False

def add_flight(flights):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id_input = input("Nhập mã chuyến bay: ")
    flight_id = flight_id_input.strip().upper()
    
    if check_duplicate_id(flight_id, flights):
        print("Lỗi: Mã chuyến bay đã tồn tại!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        
        # Bẫy lỗi định dạng thời gian bằng strptime
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
        
        duration_min = int(input("Nhập số phút bay: "))
        
        flights.append({
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration_min
        })
        print(f">> Thêm chuyến bay {flight_id} thành công!")
        
    except ValueError as e:
        # Nếu lỗi phát sinh từ datetime
        if "time data" in str(e) or "does not match format" in str(e):
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        else:
            print("Lỗi: Dữ liệu nhập vào không hợp lệ (số hành khách và số phút bay phải là số).")