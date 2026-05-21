total_revenue = 0
total_bills = 0
large_bills = 0

customer = 1

while True:
    bill = int(input(f"Khách hàng {customer} - Nhập giá trị hóa đơn: "))
 
    total_revenue += bill
    
    total_bills += 1

    if bill >= 1000000:
        large_bills += 1

    choice = input("Có muốn nhập tiếp không? (C/K): ").strip().lower()

    if choice == "k":
        break

    customer += 1

if total_bills > 0:
    large_bill_rate = (large_bills / total_bills) * 100
else:
    large_bill_rate = 0

print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bills} hóa đơn")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VND")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_bills} hóa đơn")
print(f"Tỷ lệ hóa đơn lớn đạt: {large_bill_rate}% trên tổng số đơn hàng")