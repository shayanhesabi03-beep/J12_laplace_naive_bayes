# داده های آموزشی مطابق PDF (1 = دارد، 0 = ندارد)
X_train = [
    {"جلسه": 0, "رایگان": 1, "برنده": 1},  # ایمیل 1: اسپم
    {"جلسه": 0, "رایگان": 0, "برنده": 1},  # ایمیل 2: اسپم
    {"جلسه": 1, "رایگان": 1, "برنده": 0},  # ایمیل 3: غیر اسپم
    {"جلسه": 1, "رایگان": 0, "برنده": 0},  # ایمیل 4: غیر اسپم
]
y_train = ["اسپم", "اسپم", "غیر اسپم", "غیر اسپم"]

features = ["جلسه", "رایگان", "برنده"]
k = 2  # تعداد حالت های ممکن برای هر ویژگی (1 یا 0)


def laplace_likelihood(feature, value, target_class):
    total_in_class = 0
    count_match = 0
    for row, label in zip(X_train, y_train):
        if label == target_class:
            total_in_class += 1
            if row[feature] == value:
                count_match += 1
    return (count_match + 1) / (total_in_class + k)


def calc_not_spam_score(sample):
    # محاسبه Prior کلاس غیر اسپم
    n_not_spam = sum(1 for label in y_train if label == "غیر اسپم")
    p_not_spam = n_not_spam / len(y_train)
    score = p_not_spam
    print(f"P(غیر اسپم) = {p_not_spam}")
    for f in features:
        val = sample[f]
        p = laplace_likelihood(f, val, "غیر اسپم")
        print(f"P({f}={val} | غیر اسپم) = {p}")
        score *= p
    return score


# طبق ایمیل آزمایشی PDF (جلسه ندارد، رایگان و برنده دارد)
pdf_email = {"جلسه": 0, "رایگان": 1, "برنده": 1}
print("=== ایمیل اصلی PDF ===")
print("امتیاز غیر اسپم (با لاپلاس):", calc_not_spam_score(pdf_email))

# تست برای یک داده دلخواه
custom_email = {"جلسه": 1, "رایگان": 1, "برنده": 0}
print("\n=== داده دلخواه ===")
print("امتیاز غیر اسپم (با لاپلاس):", calc_not_spam_score(custom_email))


output:

PS C:\Program Files\Microsoft VS Code> & 'C:\Users\DSI\AppData\Local\Programs\Python\Python315\python.exe' 'c:\Users\DSI\Desktop\j12_laplace_naive_bayes.py'
=== ایمیل اصلی PDF ===
P(غیر اسپم) = 0.5
P(جلسه=0 | غیر اسپم) = 0.25
P(رایگان=1 | غیر اسپم) = 0.5
P(برنده=1 | غیر اسپم) = 0.25
امتیاز غیر اسپم (با لاپلاس): 0.015625

=== داده دلخواه ===
P(غیر اسپم) = 0.5
P(جلسه=1 | غیر اسپم) = 0.75
P(رایگان=1 | غیر اسپم) = 0.5
P(برنده=0 | غیر اسپم) = 0.75
امتیاز غیر اسپم (با لاپلاس): 0.140625
PS C:\Program Files\Microsoft VS Code> 
