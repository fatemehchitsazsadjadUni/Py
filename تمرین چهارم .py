# ۱. تعریف کلاس Book
class Book:
    # ۲. متد سازنده برای دریافت عنوان، نویسنده و قیمت
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    # ۳. متدی برای نمایش اطلاعات کتاب به صورت خوانا
    def display_details(self):
        print(f"کتاب: {self.title} | نویسنده: {self.author} | قیمت: {self.price} تومان")

    # ۴. متدی برای اعمال تخفیف روی قیمت
    def apply_discount(self, percent):
        takhfif = self.price * (percent / 100)
        self.price = self.price - takhfif
        print(f"--- تخفیف {percent} درصدی روی کتاب '{self.title}' اعمال شد ---")

# ۵. کد اصلی برنامه
# ساخت دو شیء (Object) از کلاس کتاب
book1 = Book("شاهنامه", "فردوسی", 500000)
book2 = Book("هری پاتر", "جی کی رولینگ", 300000)

# نمایش اطلاعات اولیه
print("اطلاعات کتاب‌ها قبل از تخفیف:")
book1.display_details()
book2.display_details()

print("\nاجرای تغییرات:")
# اعمال تخفیف روی یکی از کتاب‌ها (مثلاً ۱۰ درصد)
book2.apply_discount(10)

# نمایش مجدد اطلاعات برای دیدن تغییرات
print("\nاطلاعات نهایی:")
book1.display_details()
book2.display_details()
