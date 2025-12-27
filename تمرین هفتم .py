import csv

# ۱. تعریف کلاس مخاطب
class Contact:
    def __init__(self, name, phone):
        # بررسی صحت شماره تلفن (فقط عدد باشد)
        if not phone.isdigit():
            raise ValueError("فرمت شماره اشتباه است")
        self.name = name
        self.phone = phone

# ۲. تعریف کلاس دفترچه تلفن
class PhoneBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, phone):
        try:
            new_person = Contact(name, phone)
            self.contacts.append(new_person)
            print("مخاطب با موفقیت اضافه شد.")
        except ValueError as e:
            # مدیریت خطای شماره تلفن
            print(f"خطا: {e}")

    def save_to_csv(self, filename):
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for c in self.contacts:
                writer.writerow([c.name, c.phone])
        print("اطلاعات ذخیره شد.")

    def load_from_csv(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                self.contacts = [] # خالی کردن لیست قبل از بارگذاری
                for row in reader:
                    try:
                        # مدیریت خرابی داده (بند دوم مدیریت خطا)
                        self.add_contact(row[0], row[1])
                    except:
                        continue # اگر سطر خراب بود برو بعدی
        except FileNotFoundError:
            print("دفترچه تلفن جدید ایجاد شد (فایل پیدا نشد).")

# ۳. رابط کاربری (منوی اصلی)
my_book = PhoneBook()
my_book.load_from_csv("contacts.csv")

while True:
    print("\n1. افزودن مخاطب\n2. نمایش همه\n3. ذخیره و خروج")
    
    try:
        choice = int(input("یک گزینه انتخاب کنید: ")) # مدیریت ورودی منو
    except ValueError:
        print("لطفاً عدد وارد کنید.")
        continue

    if choice == 1:
        esm = input("نام: ")
        shomare = input("شماره: ")
        my_book.add_contact(esm, shomare)
    
    elif choice == 2:
        print("\n--- لیست مخاطبین ---")
        for p in my_book.contacts:
            print(f"نام: {p.name} | تلفن: {p.phone}")
            
    elif choice == 3:
        my_book.save_to_csv("contacts.csv")
        print("خداحافظ!")
        break
    else:
        print("گزینه اشتباه است.")
