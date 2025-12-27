# ۱. تعریف کلاس انتزاعی Shape
class Shape:
    # ۲. تعریف متدهای انتزاعی بدون بدنه (طبق خواسته استاد با pass)
    def calculate_area(self):
        pass

    def calculate_perimeter(self):
        pass

# ۳. تعریف کلاس فرزند Rectangle (مستطیل)
class Rectangle(Shape):
    # ۴. سازنده کلاس مستطیل برای دریافت عرض و ارتفاع
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # ۶. پیاده‌سازی فرمول مساحت و محیط مستطیل
    def calculate_area(self):
        return self.width * self.height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)

# ۳. تعریف کلاس فرزند Circle (دایره)
class Circle(Shape):
    # ۵. سازنده کلاس دایره برای دریافت شعاع
    def __init__(self, radius):
        self.radius = radius

    # ۶. پیاده‌سازی فرمول مساحت و محیط دایره با عدد پی
    def calculate_area(self):
        return 3.14159 * (self.radius ** 2)

    def calculate_perimeter(self):
        return 2 * 3.14159 * self.radius

# ۷. کد اصلی برنامه
# ساخت یک لیست شامل اشیاء مختلف
shakl_ha = [
    Rectangle(10, 5),
    Circle(7)
]

print("محاسبه مساحت و محیط اشکال:")
print("-" * 30)

# حرکت روی لیست با حلقه for (نمایش قدرت چندریختی)
for item in shakl_ha:
    area = item.calculate_area()
    perimeter = item.calculate_perimeter()
    
    # تشخیص نوع شکل برای چاپ نام آن
    esm_shakl = "مستطیل" if isinstance(item, Rectangle) else "دایره"
    
    print(f"شکل: {esm_shakl}")
    print(f"مساحت: {area:.2f}")
    print(f"محیط: {perimeter:.2f}")
    print("-" * 15)
