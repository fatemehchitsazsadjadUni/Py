# ۱. تعریف لیست دانشجویان با استفاده از دیکشنری (طبق ساختار اولیه)
list_daneshjoo = [
    {
        "student_id": 1,
        "name": "علی",
        "grades": [18, 19, 20]
    },
    {
        "student_id": 2,
        "name": "زهرا",
        "grades": [15, 14, 16.5]
    }
]

# ۲. تابع برای محاسبه معدل یک دانشجو
# این تابع یک دیکشنری را به عنوان ورودی می‌گیرد
def calculate_student_gpa(daneshjoo_dict):
    nomre_ha = daneshjoo_dict["grades"] # دسترسی به لیست نمرات
    miangin = sum(nomre_ha) / len(nomre_ha) # محاسبه میانگین
    return miangin

# ۳. کد اصلی برای حرکت روی لیست و چاپ خروجی
print("گزارش معدل دانشجویان:")
print("-" * 25)

for fard in list_daneshjoo:
    # فراخوانی تابع برای هر دانشجو
    moadel = calculate_student_gpa(fard)
    
    # چاپ نام و معدل
    is_fard = fard["name"]
    print(f"نام: {is_fard} | معدل: {moadel:.2f}")
