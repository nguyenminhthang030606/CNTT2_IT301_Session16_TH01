"""Bảng giá rau củ trong ngày của Bách Hóa Xanh."""


def make_items():
    return [["Cải ngọt", 18000], ["Cà chua", 25000],
            ["Hành lá", 8000], ["Khoai tây", 32000],
            ["Cà rốt", 22000]]


def check_price(text):
    try:
        price = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    if not 1000 <= price <= 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    return price


def find_index(items, name):
    name = name.strip().lower()

    for i in range(len(items)):
        if items[i][0].lower() == name:
            return i

    return -1


def add_item(items, name, price_text):
    name = name.strip()

    if not name:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, name) != -1:
        raise ValueError("Mặt hàng đã tồn tại")

    price = check_price(price_text)
    items.append([name, price])

    return name


def update_price(items, name, price_text):
    index = find_index(items, name)

    if index == -1:
        raise ValueError("Không tìm thấy mặt hàng")

    new_price = check_price(price_text)
    old_price = items[index][1]

    items[index][1] = new_price

    return items[index][0], old_price, new_price


def sort_by_price(items):
    a = [item[:] for item in items]
    n = len(a)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if (a[j][1], a[j][0].lower()) < (
                a[min_index][1], a[min_index][0].lower()
            ):
                min_index = j

        a[i], a[min_index] = a[min_index], a[i]

    return a


def cheapest(items, k_text):
    try:
        k = int(k_text)
    except ValueError:
        raise ValueError("k phải là số nguyên")

    if not 1 <= k <= len(items):
        raise ValueError(f"k phải từ 1 đến {len(items)}")

    return sort_by_price(items)[:k]