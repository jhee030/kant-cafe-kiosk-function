# 카페 키오스크 2 - 함수로 묶기
# 이 코드는 이미 잘 돌아갑니다. TODO 1번부터 하나씩 함수로 만들어 보세요.
# 하나 바꿀 때마다 실행해서 결과가 전과 똑같은지 확인하세요.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []

# ===== 함수 만드는 곳 =====
# 아래 키오스크 코드를 보고 함수로 만들어 보세요. 매개변수와 return은 직접 정합니다.

# TODO 1. print_menu : 메뉴판을 출력한다

def print_menu():
    print("=== 카페 키오스크 ===")
    for menu in menus:
        print(f"{menu['id']}. {menu['name']} - {menu['price']}원")
    print("0. 결제하기")

# TODO 2. find_menu : 번호에 맞는 메뉴를 찾는다

def find_menu(choice, count = 0):

    selected = None
    for menu in menus:
        if menu["id"] == choice:
            selected = menu

    if selected is None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        return 0

    return selected

# TODO 3. add_to_cart : 고른 메뉴를 장바구니에 담는다

def add_to_cart():
    cart.append({"name": find_menu(choice)["name"], "price": find_menu(choice)["price"], "count": count})

# TODO 4. calc_total : 장바구니의 합계를 구한다

def calc_total(cart):
    total = 0
    for item in cart:
        total += item["price"] * item["count"]
    return total

# TODO 5. print_receipt : 영수증을 출력한다

def print_receipt(cart):
    print("=== 영수증 ===")
    for item in cart:
        amount = item["price"] * item["count"]
        print(f"{item['name']} x {item['count']} = {amount}원")

    print(f"합계: {calc_total(cart)}원")

    final_total = calc_discount()

    print(f"결제 금액: {final_total}원")

# TODO 6. calc_discount : 할인 금액 구하기, 기본 할인율 10%

def calc_discount(discount_rate = 10):
    final_total = calc_total(cart)
    if calc_total(cart) >= 10000:
        discount = calc_total(cart) * discount_rate // 100
        final_total -= discount
        print(f"할인: -{discount}원")
        return final_total
    else:
        return final_total

# ===== 키오스크 시작 =====
print_menu()

while True:
    choice = int(input("메뉴 번호: "))
    if choice == 0:
        break

    if find_menu(choice) == 0:
        continue

    count = int(input("수량: "))
    if count < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue

    add_to_cart()
    
if len(cart) == 0:
    print("주문 내역이 없습니다.")
else:
    print_receipt(cart)