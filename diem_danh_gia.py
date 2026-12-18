"""Điểm đánh giá trung bình của tài xế Xanh SM và cảnh báo tài xế cần nhắc nhở."""


def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def is_valid_stars(stars):
    """Có sẵn. Số sao hợp lệ: số nguyên từ 1 đến 5."""
    return isinstance(stars, int) and 1 <= stars <= 5


def averages_v1(ratings, drivers):
    """Giải pháp 1: dict tài xế -> (trung bình làm tròn 2 chữ số, số đánh giá hợp lệ); chưa có đánh giá thì (None, 0)."""
    result = {}

    for driver in drivers:
        driver_code = normalize(driver)

        total = 0
        count = 0

        for code, stars in ratings:
            code = normalize(code)

            if code == driver_code and is_valid_stars(stars):
                total += stars
                count += 1

        if count == 0:
            result[driver_code] = (None, 0)
        else:
            average = round(total / count, 2)
            result[driver_code] = (average, count)

    return result

def averages_v2(ratings, drivers):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    totals = {}
    counts = {}

    for driver in drivers:
        driver_code = normalize(driver)

        if driver_code not in totals:
            totals[driver_code] = 0
            counts[driver_code] = 0

    for code, stars in ratings:
        if is_valid_stars(stars):
            driver_code = normalize(code)

            if driver_code in totals:
                totals[driver_code] += stars
                counts[driver_code] += 1

    result = {}

    for driver in drivers:
        driver_code = normalize(driver)

        if counts[driver_code] == 0:
            result[driver_code] = (None, 0)
        else:
            average = round(totals[driver_code] / counts[driver_code], 2)
            result[driver_code] = (average, counts[driver_code])

    return result

def warning_lines(ratings, drivers, threshold):
    """Dòng cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và trung bình dưới threshold."""
    averages = averages_v2(ratings, drivers)

    result = []

    for driver in drivers:
        driver_code = normalize(driver)
        average, count = averages[driver_code]

        if count >= 3 and average < threshold:
            line = (f"{driver_code}: {average} sao " f"({count} đánh giá) - cần nhắc nhở")
            result.append(line)

    if len(result) == 0:
        return ["Không có tài xế cần nhắc nhở"]

    return result

if __name__ == "__main__":
    ratings = [("TX1001", 5), ("TX1002", 3), ("tx1001 ", 4), ("TX1003", 4), ("TX1002", 4), ("TX1002", 3),
               ("TX1003", 6), ("TX1003", 3), ("TX1002", 0), ("TX1009", 5), ("TX1003", 4), ("TX1001", 5)]
    drivers = ["TX1001", "TX1002", "TX1003", "TX1004"]
    print(averages_v2(ratings, drivers))
    for line in warning_lines(ratings, drivers, 3.8):
        print(line)
    print(averages_v1(ratings, drivers) == averages_v2(ratings, drivers))