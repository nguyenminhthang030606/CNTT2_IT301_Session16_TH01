"""Bảng giá rau củ trong ngày của Bách Hóa Xanh."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập hàng."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000],
            ["Hành lá", 8000], ["Khoai tây", 32000],
            ["Cà rốt", 22000]]


def _read_number(text, minimum, maximum, message):
    """Kiểm tra số nguyên trong khoảng cho phép."""
    text = str(text).strip()

    try:
        value = int(text)
    except ValueError:
        raise ValueError(message) from None

    if not text.isdecimal() or not minimum <= value <= maximum:
        raise ValueError(message)

    return value


def check_price(text):
    """Kiểm tra giá từ 1000 đến 500000."""
    return _read_number(
        text, 1000, 500000,
        "Giá phải là số nguyên từ 1000 đến 500000"
    )


def _name_key(name):
    """Chuẩn hóa tên để so sánh."""
    return name.strip().casefold()


def find_index(items, name):
    """Tìm vị trí mặt hàng, không có trả về -1."""
    target = _name_key(name)

    for index, (item_name, _) in enumerate(items):
        if _name_key(item_name) == target:
            return index

    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối danh sách."""
    name = name.strip()

    if not name:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, name) != -1:
        raise ValueError(f"Mặt hàng đã có: {name}")

    price = check_price(price_text)
    items.append([name, price])

    return name


def update_price(items, name, price_text):
    """Cập nhật giá mặt hàng đã tồn tại."""
    name = name.strip()

    if not name:
        raise ValueError("Tên mặt hàng không được để trống")

    index = find_index(items, name)

    if index == -1:
        raise ValueError(f"Không có mặt hàng {name}")

    new_price = check_price(price_text)
    item_name, old_price = items[index]

    items[index][1] = new_price

    return item_name, old_price, new_price


def _select_cheapest(items, k):
    """Selection sort chọn k mặt hàng rẻ nhất."""

    rows = [item[:] for item in items]
    n = len(rows)

    for i in range(min(k, n - 1)):
        min_index = i

        for j in range(i + 1, n):
            name, price = rows[j]
            min_name, min_price = rows[min_index]

            if price < min_price or (
                price == min_price
                and _name_key(name) < _name_key(min_name)
            ):
                min_index = j

        if min_index != i:
            rows[i], rows[min_index] = rows[min_index], rows[i]

    return rows[:k]


def sort_by_price(items):
    """Trả về bảng giá mới theo thứ tự tăng dần."""
    return _select_cheapest(items, len(items))


def cheapest(items, k_text):
    """Trả về k mặt hàng rẻ nhất."""
    n = len(items)

    k = _read_number(
        k_text, 1, n,
        f"Số mặt hàng phải từ 1 đến {n}"
    )

    return _select_cheapest(items, k)