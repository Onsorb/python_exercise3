print("ماشین‌حساب چندکاره هوشمند 🤖")
print("-" * 30)

while True:
    num1 = float(input("عدد اول را وارد کنید: "))
    num2 = float(input("عدد دوم را وارد کنید: "))

    print("\nانتخاب کنید:")
    print("1. جمع (+)")
    print("2. تفریق (-)")
    print("3. ضرب (*)")
    print("4. تقسیم (/)")
    print("5. خروج")

    choice = input("شماره انتخاب: ")

    if choice == "1":
        print(f"نتیجه: {num1} + {num2} = {num1 + num2}")
    elif choice == "2":
        print(f"نتیجه: {num1} - {num2} = {num1 - num2}")
    elif choice == "3":
        print(f"نتیجه: {num1} * {num2} = {num1 * num2}")
    elif choice == "4":
        if num2 != 0:
            print(f"نتیجه: {num1} / {num2} = {num1 / num2:.2f}")
        else:
            print("خطا: تقسیم بر صفر ممکن نیست!")
    elif choice == "5":
        print("خروج از برنامه. خداحافظ! 👋")
        break
    else:
        print("انتخاب نامعتبر!")

    print("-" * 30)
