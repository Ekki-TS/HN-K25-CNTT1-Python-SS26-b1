# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Lỗi 1: Bỏ quên hàm super()
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def __gt__(self, other):
        return self.attack_power + self.bonus_armor > other.attack_power + other.bonus_armor

# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
if (w1).__gt__(w2): 
    print(f"{w1.name} mạnh hơn {w2.name}!")
else: 
    print(f"{w2.name} mạnh hơn hoặc hòa!")

    
    
"""
1. Giải thích chi tiết tại sao dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError?
Lập trình viên đã thiếu cú pháp gì trong hàm __init__ của lớp Warrior?
=> Bị lỗi vì thiếu tham chiếu hàm super() lên lớp cha của chỉ số name, hp với attack_power nên bị thiếu attribute nên văng lỗi

2. Nếu không dùng super().__init__(...), làm cách nào khác (dù không được khuyến khích) 
để gọi hàm khởi tạo của Character trực tiếp từ bên trong Warrior?
=> thì phải khai báo chay từng biến lại như self.name = name , self.hp = hp , => bị lặp lại 

3. Bài toán Toán tử: Giả sử Lỗi 1 đã được sửa. Khi chương trình chạy đến dòng if w1 > w2:,
console sẽ in ra lỗi (Exception) tên là gì? Tại sao dấu > lại vô tác dụng với 2 đối tượng tự định nghĩa?
=> không cho dùng trực tiếp ký hiệu toán tử số học ">" mà phải dùng magic method trong trường hợp này là __gt__ viết tắt của greater then - lớn hơn 

4. Để dấu > hoạt động và so sánh 2 chiến binh dựa trên hàm get_total_power(), 
bạn cần khai báo thêm "Dunder method" (Magic method) nào vào trong lớp Warrior? Hàm này nhận vào mấy tham số?
=> cần khai báo thêm đuner_method __gt__ để so sánh lớn hơn . hàm nàn nhận 2 tham số 1 là chỉ số tấn công 2 là chỉ số phòng thủ 


"""
    
    
    
    