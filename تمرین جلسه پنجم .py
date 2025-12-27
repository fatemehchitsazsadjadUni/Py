# ۱. تعریف کلاس والد (وسیله نقلیه)
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_info(self):
        print(f"برند: {self.brand} | سال ساخت: {self.year}")

# ۲. تعریف کلاس فرزند ماشین که از Vehicle ارث می‌برد
class Car(Vehicle):
    def __init__(self, brand, year, num_doors):
        # فراخوانی سازنده والد
        super().__init__(brand, year)
        self.num_doors = num_doors

    # ۴. بازنویسی متد نمایش اطلاعات
    def display_info(self):
        super().display_info() # فراخوانی اطلاعات والد
        print(f"تعداد درب‌ها: {self.num_doors}")

# ۳. تعریف کلاس فرزند موتور که از Vehicle ارث می‌برد
class Motorcycle(Vehicle):
    def __init__(self, brand, year, has_sidecar):
        super().__init__(brand, year)
        self.has_sidecar = has_sidecar

    # بازنویسی متد نمایش اطلاعات
    def display_info(self):
        super().display_info()
        vaziyat = "دارد" if self.has_sidecar else "ندارد"
        print(f"کابین بغل (Sidecar): {vaziyat}")

# ۵. ساخت شیء از هر سه کلاس و نمایش اطلاعات
print("--- اطلاعات وسیله نقلیه عمومی ---")
v1 = Vehicle("Toyota", 2020)
v1.display_info()

print("\n--- اطلاعات ماشین ---")
c1 = Car("Peugeot", 1401, 4)
c1.display_info()

print("\n--- اطلاعات موتور ---")
m1 = Motorcycle("Honda", 2022, False)
m1.display_info()
