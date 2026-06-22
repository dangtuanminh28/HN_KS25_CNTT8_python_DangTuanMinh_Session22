'''
1. Đặt 1 break point dòng if distance >= 20: nhập distance == 25
Khi đó điều kiện base_rate: 
    Trước khi chạy: base_rate = 30000 (Hệ thống đang nhận đúng phí "express")
    Sau khi chạy: base_rate = 10000 (Bị gán đè hoàn toàn thay vì cộng dồn)

2. Do level=logging.WARNING log INFO có độ ưu tiên thấp hơn WARNING nên nó không được in ra
Cách sửa: Cần sửa tham số level trong logging.basicConfig() thành logging.INFO

3. Vị trí lỗi: code base_rate = 10000 trong điều kiện if distance >= 20: 
Vì thay vì cộng dồn chi phí, câu lệnh gán toán tử '=', nên nó gán giá trị và kết quả cuối cùng bị giảm đi thay vì được phụ thu thêm
'''

import logging

# Thay đổi level thành INFO để hiển thị đầy đủ luồng chạy của hệ thống
logging.basicConfig(
    level=logging.INFO, 
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách"""
    logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
    # Chặn dữ liệu sai từ đầu bằng cách ném ngoại lệ thay vì âm thầm trả về số lỗi
    if distance <= 0:
        logger.error(f"Khoảng cách vận chuyển không hợp lệ: {distance}")
        raise ValueError("Distance must be positive")

    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000
    # Thay đổi toán tử '=' thành '+='
    if distance >= 20:
        base_rate += 10000 
        
    return float(base_rate)

def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính tổng chi phí vận chuyển cuối cùng dựa trên trọng lượng hàng hóa"""
    if weight < 0:
        raise ValueError("Trọng lượng hàng hóa không được âm")
        
    base_rate = get_shipping_rate(method, distance)
    
    # Tính toán tổng chi phí
    total_cost = base_rate + (weight * 2000)
    logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost}")
    return total_cost

if __name__ == "__main__":
    print("--- Case 1: Kiểm tra lỗi logic biên ---")
    calculate_final_shipping(3.5, 25, "express")   
    print("--- Case 2: Kiểm tra lỗi dữ liệu đầu vào ---")
    try:
        calculate_final_shipping(2.0, -5, "standard")  
    except ValueError:
        print(f"Lỗi dữ liệu không hợp lệ!")