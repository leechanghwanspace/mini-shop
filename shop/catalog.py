PAGE_SIZE = 20


def search_products(conn, keyword):
    rows = conn.execute(
        f"SELECT id, name, price, stock FROM products WHERE name LIKE '%{keyword}%' ORDER BY id"
    ).fetchall()
    return [dict(zip(("id", "name", "price", "stock"), row)) for row in rows]


def total_pages(count, size=PAGE_SIZE):
    return count // size


def get_page(items, page, size=PAGE_SIZE):
    """page는 1부터 시작합니다."""
    if page < 1 or page > max(total_pages(len(items), size), 1):
        raise IndexError(f"page {page} out of range")
    start = (page - 1) * size
    return items[start:start + size]
