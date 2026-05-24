'''
input:
Số lượng phòng học cần kiểm tra
Số hàng ghế của từng phòng
Số ghế trên mỗi hàng
ép kiểu số nguyên
output:
trả về số hàng và số ghế dạng str và hiện thị bằng *
các bước:
b1: nhập số lượng phòng, kiểm tra không được <= 0 sai break
b2: nhập số hàng, kiểm tra không được <= 0 sai continue để bỏ qua phòng đó
b3: nhập số ghế trong hàng, kiểm tra không quá 10 ghế 1 hàng sai break
b4: hiển thị * theo số hàng và số ghế kết thúc.
'''

while True:
    total_room = int(input("Số lượng phòng học cần kiểm tra: "))
    if total_room <= 0:
        print("Số lượng phòng học không hợp lệ")
        break
    for i in range(total_room):
        total_tier = int(input(f"Số hàng ghế của phòng {i + 1}: "))
        if total_tier <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        total_chair = int(input("Số lượng ghế mỗi hàng: "))
        if total_chair > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        for j in range(total_tier):
            print("* " * total_chair)
    break