# Phân tích và thiết kế: chuỗi ngày doanh thu tăng liên tiếp

## 1. Input / Output
| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `longest_growth_streak(revenues)` | List chứa doanh thu từng ngày| độ dài chuỗi dài nhất, ngày bắt đầu, số lần so sánh | [] trả về (0, None, 0); [10] (1, 1, 0); không có hai ngày tăng liên tiếp thì trả về độ dài 1, ngày bắt đầu 1 |
| `streak_message(revenues)` | List chứa doanh thu từng ngày | Chuỗi thông báo cho người bán | [] trả về "Chưa có dữ liệu doanh thu"; không có hai ngày tăng liên tiếp trả về tb "Chưa có hai ngày liên tiếp nào doanh thu tăng" |

## 2. Các biến cần giữ và thời điểm cập nhật chuỗi dài nhất
streak: Độ dài chuỗi tăng đang xét
day_start: Ngày bắt đầu chuỗi đang xé
longest_streak: Độ dài chuỗi tăng dài nhất đã tìm đc
longest_start: Ngày bắt đầu chuỗi dài nhất
comparison: Số lần so sánh

**Cách hoạt động:**
1. Khởi tạo chuỗi hiện tại và chuỗi dài nhất có độ dài bằng 1
2. Duyệt danh sách từ ngày thứ 2 đến ngày cuối cùng
3. So sánh doanh thu ngày hiện tại với ngày trước đó:
   - Nếu doanh thu hiện tại lớn hơn ngày trước: tăng streak lên 1, đánh dấu chuỗi dài nhất đang là số 2
   - Nếu doanh thu hiện tại nhỏ hơn hoặc bằng ngày trước: đặt lại streak = 1 và cập nhật day_start thành ngày hiện tại, nghĩa là nếu đang 25, ngày tiếp là 20 thì phải gán lại day_start=20 rồi xét tiếp
4. Nếu streak > longest_streak, cập nhật longest_streak = streak và longest_start = day_start
5. Chỉ cập nhật khi lớn hơn, không cập nhật khi bằng nhau nên nếu có hai chuỗi dài bằng nhau thì sẽ lấy chuỗi xuất hiện sớm hơn

**Xử lý bẫy 3:**
Sau vòng lặp, kết quả longest_streak đc được cập nhật lại luôn ngay khi chuỗi đạt độ dài mới, để nếu chuỗi tăng kéo dài đến ngày cuối cùng thì vẫn được ghi nhận, nghĩa là đến ngày 6, chuỗi dài 4 ngày đã lưu lại luôn, không cần đợi ngày tiếp theo để so sánh nữa
Nếu danh sách rỗng, trả về (0, None, 0) ngay từ đầu

## 3. Bảng chạy tay trên ví dụ ở mục 1
Dữ liệu: [12, 15, 15, 18, 21, 25, 20, 22, 30]

| Ngày | Doanh thu | Tăng so với hôm trước? | streak | day_start | longest_streak | longest_start | comparison |
|---|---:|---|---:|---:|---:|---:|---:|
| 1 | 12 | - | 1 | 1 | 1 | 1 | 0 |
| 2 | 15 | Có | 2 | 1 | 2 | 1 | 1 |
| 3 | 15 | Không | 1 | 3 | 2 | 1 | 2 |
| 4 | 18 | Có | 2 | 3 | 2 | 1 | 3 |
| 5 | 21 | Có | 3 | 3 | 3 | 3 | 4 |
| 6 | 25 | Có | 4 | 3 | 4 | 3 | 5 |
| 7 | 20 | Không | 1 | 7 | 4 | 3 | 6 |
| 8 | 22 | Có | 2 | 7 | 4 | 3 | 7 |
| 9 | 30 | Có | 3 | 7 | 4 | 3 | 8 |

Kết quả cuối cùng, sẽ có:
- Chuỗi tăng dài nhất là 4 ngày từ 15 đến 25
- Bắt đầu từ ngày 3, kết thúc ngày 6
- Có 8 lần so sánh
Kết quả trả về: (4, 3, 8)

## 4. Mã giả
Hàm longest_growth_streak(revenues):
    Nếu danh sách rỗng:
        Trả về (0, None, 0)
        
    Khởi tạo:
        streak = 1
        day_start = 1
        longest_streak = 1
        longest_start = 1
        comparison = 0

    Duyệt từ vị trí 1 đến cuối danh sách:
        comparison = comparison + 1 

        Nếu doanh thu ngày hiện tại > doanh thu ngày trước:
            streak = streak + 1

        Ngược lại:
            Gán lại streak = 1
            day_start = vị trí hiện tại + 1

        Nếu streak > longest_streak:
            longest_streak = streak
            longest_start = day_start

    Trả về (longest_streak, longest_start, comparison)

## 5. Độ phức tạp
| Cách làm | Thời gian | Bộ nhớ phụ | Số bước với 1.000 ngày tăng đều |
|---|---|---|---|
| Xét mọi ngày bắt đầu | O(n²) | O(1) | 999 + 998 + ... + 1 = 499.500 lần so sánh |
| Duyệt một lượt | O(n) | O(1) | 999 lần so sánh |

**Giải thích:**
- Cách xét mọi ngày bắt đầu: Khi doanh thu tăng đều, mỗi ngày bắt đầu lại phải so sánh với toàn bộ những ngày phía sau. Vì vậy, số lần so sánh tăng theo cấp số cộng n*(n-1)/2, tách ra thành (n^2-n)/2 nên có độ phức tạp O(n²).
- Cách duyệt một lượt: Mỗi cặp ngày liền nhau chỉ cần so sánh một lần. Với n ngày có đúng n - 1 lần so sánh, nên độ phức tạp là O(n).
- Bộ nhớ phụ O(1) vì chỉ sử dụng một số biến đơn, không tạo danh sách phụ hay sắp xếp dữ liệu j cả

## 6. Thêm chuỗi ngày giảm liên tiếp dài nhất

Có thể tìm chuỗi doanh thu giảm dài nhất ngay trong cùng một lượt duyệt, không cần duyệt thêm lần nữa

Cách thực hiện:
- Thêm các biến decrease và longest_decrease để lưu độ dài chuỗi giảm hiện tại và chuỗi giảm dài nhất
- Tương tự với chuỗi tăng dài nhất, nếu doanh thu ngày hiện tại nhỏ hơn ngày trước thì tăng độ dài chuỗi giảm lên 1
- Nếu doanh thu ngày hiện tại lớn hơn hoặc bằng ngày trước thì đặt lại độ dài chuỗi giảm về 1
- Khi chuỗi giảm hiện tại dài hơn chuỗi giảm dài nhất thì cập nhật kết quả

Như vậy, trong một lượt duyệt có thể theo dõi đồng thời cả chuỗi tăng và chuỗi giảm dài nhất
Độ phức tạp thời gian vẫn là O(n), bộ nhớ phụ vẫn là O(1)