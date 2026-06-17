import math

def display_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i, flight in enumerate(flights, 1):
        # Cứ 10 khách 1 thùng, làm tròn lên
        water_bottles = math.ceil(flight['passengers'] / 10)
        print(f"{i}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {water_bottles} thùng nước.")