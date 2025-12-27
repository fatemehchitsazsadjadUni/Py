import tkinter as tk
from tkinter import messagebox

# ۳. منطق و مدیریت خطا
def mohasebe_dong():
    try:
        # دریافت مقادیر از ورودی‌ها و تبدیل به عدد
        kolle_pool = float(entry_bill.get())
        tedad_nafarat = int(entry_people.get())
        
        # محاسبه سهم هر نفر
        sahm = kolle_pool / tedad_nafarat
        
        # نمایش نتیجه در messagebox
        messagebox.showinfo("نتیجه", f"سهم هر نفر: {sahm:,.0f} تومان")
        
    except ValueError:
        # مدیریت خطا در صورت وارد کردن حروف یا خالی بودن (طبق الزامات)
        messagebox.showwarning("خطای ورودی", "لطفاً برای مبلغ و تعداد نفرات، عدد وارد کنید!")
    except ZeroDivisionError:
        messagebox.showwarning("خطا", "تعداد نفرات نمی‌تواند صفر باشد!")

# ایجاد پنجره اصلی
root = tk.Tk()
root.title("ماشین حساب دنگ")
root.geometry("300x200")

# ۱. ایجاد فیلدهای ورودی (Entry) و لیبل‌ها
tk.Label(root, text="مبلغ کل صورت‌حساب:").pack(pady=5)
entry_bill = tk.Entry(root)
entry_bill.pack()

tk.Label(root, text="تعداد نفرات:").pack(pady=5)
entry_people = tk.Entry(root)
entry_people.pack()

# ۲. دکمه محاسبه با متن مورد نظر
btn_calc = tk.Button(root, text="محاسبه سهم هر نفر", command=mohasebe_dong)
btn_calc.pack(pady=20)

root.mainloop()
