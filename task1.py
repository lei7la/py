from math import isclose

def triangle_type(sides):
    a, b, c = sorted(sides)
    if a + b <= c:
        return "Üçbucaq düzəlmir (tərəflər şərti ödəmir)"
    if a == b == c:
        return "Bərabərtərəfli üçbucaq"
    elif a == b or b == c or a == c:
        return "Bərabəryanlı üçbucaq"
    else:
        return "Müxtərəfli üçbucaq"

def quad_type(sides):
    a, b, c, d = sides
    # çox sadə yoxlama (tam dəqiq deyil, çünki bucaqlar verilmir)
    if a == b == c == d:
        return "Romb (əgər bucaqlar 90°-dirsə Kvadrat)"
    elif a == c and b == d:
        return "Paralelogram (əgər bucaqlar 90°-dirsə Düzbucaqlı)"
    elif a == b or b == c or c == d or a == d:
        return "Kait"
    else:
        return "Adi dördbucaq"

def main():
    n = int(input("Tərəflərin sayını daxil edin: "))
    if n < 3:
        print("Fiqur yaranmır!")
        return

    # tərəfləri daxil et
    sides = list(map(float, input(f"{n} tərəfi boşluqla ayıraraq daxil edin: ").split()))
    if len(sides) != n:
        print(f"Səhv: {n} tərəf daxil etməlisiniz.")
        return

    if n == 3:
        print("Fiqur: Üçbucaq")
        print("Növ:", triangle_type(sides))
    elif n == 4:
        print("Fiqur: Dördbucaq")
        print("Növ:", quad_type(sides))
    else:
        # 5 və çox üçün sadə yoxlama
        if all(isclose(sides[i], sides[0]) for i in range(1, n)):
            print(f"Fiqur: {n}-bucaq")
            print("Növ: Müntəzəm")
        else:
            print(f"Fiqur: {n}-bucaq")
            print("Növ: Qeyri-müntəzəm")

if __name__ == "__main__":
    main()
