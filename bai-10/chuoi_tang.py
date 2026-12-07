"""Tìm chuỗi ngày doanh thu tăng liên tiếp dài nhất của gian hàng trên Shopee."""


def longest_growth_streak(revenues):
    """Trả về (độ dài chuỗi dài nhất, ngày bắt đầu tính từ 1, số lần so sánh) (xem đề, mục 2.1)."""
    if len(revenues) == 0:
        return (0, None, 0)

    streak = 1
    day_start = 1
    longest_streak = 1
    longest_start = 1
    comparison = 0

    for i in range(1, len(revenues)):   # mình sẽ đếm từ ngày thứ 2
        comparison += 1
        if revenues[i] > revenues[i-1]:  # bắt đầu ss ngày 2 với ngày 1 vì nếu lấy lun ngày 1 thì ko ngày có ngày để ss
            streak += 1
        else:   # nếu ngày có thông số <= thông số ngày hiện tại
            streak = 1   # reset lại
            day_start = i + 1    # khi đã có dấu hiệu ko tăng thì bắt buộc gán lại đúng ngày mình đang xét 

        if streak > longest_streak:
            longest_streak = streak
            longest_start = day_start

    return (longest_streak, longest_start, comparison)


def streak_message(revenues):
    """Trả về thông báo cho người bán (xem đề, mục 2.2)."""
    if len(revenues) == 0:
        return "Chưa có dữ liệu doanh thu."
    longest_streak, start, comparison = longest_growth_streak(revenues)
    if longest_streak == 1:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    end = start + longest_streak - 1 
    return f'Chuỗi tăng dài nhất: {longest_streak} ngày, từ ngày {start} đến ngày {end}.'


if __name__ == "__main__":
    week = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print("Tháng 11:", longest_growth_streak(week))
    print(streak_message(week))
    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))
    print("1.000 ngày:", longest_growth_streak(list(range(1000)))[2], "lần so sánh")
