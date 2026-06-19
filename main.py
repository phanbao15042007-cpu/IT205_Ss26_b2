# 1. Phân tích lỗi (Code Review)
# (1) Vòng lặp for và Tính Đa Hình:
# Vòng lặp for hero in team_heroes: hero.use_ultimate() gọi cùng một phương thức use_ultimate() trên nhiều đối tượng khác nhau (Mage, Assassin) thông qua interface chung của lớp cha (Hero). Nó không cần biết chính xác đối tượng đó thuộc lớp con nào (tư duy Duck Typing), mỗi đối tượng sẽ tự động thực thi đúng phiên bản use_ultimate() của riêng nó.

# (2) Thời điểm ném lỗi của Legacy Code:
# Trong code cũ, đối tượng Assassin vẫn khởi tạo bình thường và lỗi chỉ phát nổ vào thời điểm giao tranh tổng (khi hàm được gọi tới). Việc báo lỗi muộn màng này là thảm họa vì trò chơi đã tốn tài nguyên tải map, trận đấu đang diễn ra thì đột ngột văng game (crash), làm gián đoạn hoàn toàn trải nghiệm của người chơi.

# (3) Thời điểm ném lỗi khi dùng thư viện abc:
# Nếu sử dụng Abstract Base Classes, một lớp con không ghi đè đủ các phương thức trừu tượng sẽ không thể khởi tạo được. Lỗi (TypeError) sẽ văng ra ngay lúc loading ván đấu (khoảnh khắc Assassin() được khởi tạo), chặn đứng việc vào trận có chứa đối tượng lỗi.

# (4) Thể hiện của nguyên lý Fail Fast:
# Thay vì để lỗi tiềm ẩn sâu bên trong luồng xử lý và chỉ bộc phát khi thỏa mãn điều kiện nhất định, thư viện abc giúp phát hiện lỗi cấu trúc (thiếu hàm) ngay tại thời điểm khởi tạo đối tượng. Lập trình viên sẽ bị buộc phải đối mặt và sửa lỗi ngay lập tức, ngăn chặn hoàn toàn khả năng lỗi rò rỉ đến tay người dùng cuối.

from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng…")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()