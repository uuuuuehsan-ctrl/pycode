import tkinter as tk
from difflib import SequenceMatcher

#ها ديکشنري
diseases = {
    "سرماخوردگی": {
        "symptoms": ["آبریزش بینی", "سرفه", "تب خفیف", "گلودرد"],
        "treatment": "ستراحت و گرم نگه داشتن بدن، غرغره آب نمک، مصرف سوپ مرغ و سبزیجات تازه، مصرف میوه ها و سبزیجات و مکمل های حاوی ویتامین C"
    },
    "دیسک کمر": {
        "symptoms": ["درد تیرکشنده به پا", "بی‌حسی", "گزگز", "بدتر شدن با خم شدن"],
        "treatment": "استراحت نسبی، فیزیوتراپی، کمپرس گرم، داروهای ضدالتهاب"
    },
    "گرفتگی عضلات کمر": {
        "symptoms": ["درد ناگهانی", "سفت شدن عضله", "بدتر شدن با حرکت"],
        "treatment": "گرما، ماساژ، کشش سبک، استراحت"
    },
    "آرتروز ستون فقرات": {
        "symptoms": ["درد مزمن", "خشکی صبحگاهی", "محدودیت حرکت"],
        "treatment": "ورزش مخصوص، کنترل وزن، داروهای ضدالتهاب"
    },
    "سیاتیک": {
        "symptoms": ["درد از کمر تا پا", "بی‌حسی", "سوزن‌سوزن", "تشدید با نشستن طولانی"],
        "treatment": "فیزیوتراپی، حرکات اصلاحی، کمپرس گرم"
    },
    "سنگ کلیه": {
        "symptoms": ["درد پهلو", "درد موجی", "سوزش ادرار", "خون در ادرار"],
        "treatment": "آب زیاد، دارو، در موارد شدید سنگ‌شکنی"
    },
    "عفونت کلیه": {
        "symptoms": ["درد پهلو یا کمر", "تب و لرز", "تکرر ادرار"],
        "treatment": "آنتی‌بیوتیک، مایعات زیاد، استراحت"
    },
    "تنگی کانال نخاعی": {
        "symptoms": ["درد هنگام راه رفتن", "بی‌حسی پاها", "بهبود با نشستن"],
        "treatment": "فیزیوتراپی، ورزش، کنترل وزن"
    },
    "کیفوز (قوز پشت)": {
        "symptoms": ["درد کمر", "خستگی", "وضعیت نادرست نشستن"],
        "treatment": "اصلاح نشستن، ورزش تقویتی، فیزیوتراپی"
    },
    "عفونت ستون فقرات": {
        "symptoms": ["درد شدید مداوم", "تب", "ضعف یا بی‌حسی"],
        "treatment": "درمان تخصصی با آنتی‌بیوتیک"
    },
    "کمبود ویتامین D": {
        "symptoms": ["درد استخوان", "خستگی", "ضعف عضلات"],
        "treatment": "مکمل ویتامین D تحت نظر پزشک، نور خورشید"
    },
    "تب مالت (بروسلوز)": {
        "symptoms": ["تب موجی", "تعریق شبانه", "درد مفاصل", "خستگی"],
        "treatment": "داکسی‌سایکلین + ریفامپین، استراحت"
    },
    "بیماری لایم (پیشرفته‌تر)": {
        "symptoms": ["لکه دایره‌ای", "تب", "لرز", "درد بدن", "خستگی"],
        "treatment": "آنتی‌بیوتیک مثل داکسی‌سایکلین"
    },
    "تب دانگ": {
        "symptoms": ["تب بالا", "درد پشت چشم", "درد استخوان", "دانه پوستی"],
        "treatment": "مایعات زیاد، کنترل تب، استراحت"
    },
    "مننژیت ویروسی": {
        "symptoms": ["سردرد شدید", "سفتی گردن", "تهوع", "حساسیت به نور"],
        "treatment": "مایعات، استراحت"
    },
    "تب": {
        "symptoms": ["تب بالا", "تعریق", "سردرد", "درد قفسه سینه"],
        "treatment": "داکسی‌سایکلین"
    },
    "آنفولانزا": {
        "symptoms": ["تب بالا", "بدن‌درد", "خستگی شدید", "سرفه", "سردرد"],
        "treatment": "داروهای ضدویروس در صورت تجویز پزشک، استراحت و مایعات"
    },
    "گاستروانتریت": {
        "symptoms": ["اسهال", "استفراغ", "درد شکم", "تب"],
        "treatment": "هیدراتاسیون و رژیم سبک"
    },
    "آلارژی فصلی": {
        "symptoms": ["عطسه", "خارش چشم", "آبریزش بینی"],
        "treatment": "آنتی‌هیستامین، اجتناب از آلرژن"
    },
    "سینوزیت": {
        "symptoms": ["گرفتگی بینی", "درد صورت", "سردرد"],
        "treatment": "بخور گرم، مایعات، در صورت نیاز آنتی‌بیوتیک"
    },
    "اوتیت مدیا": {
        "symptoms": ["درد گوش", "تب", "کاهش شنوایی"],
        "treatment": "آنتی‌بیوتیک، مسکن"
    },
    "عفونت ادراری": {
        "symptoms": ["سوزش ادرار", "تکرر ادرار", "درد زیر شکم"],
        "treatment": "آنتی‌بیوتیک، مایعات فراوان"
    },
    "آپاندیسیت": {
        "symptoms": ["درد حاد شکم", "تهوع", "استفراغ"],
        "treatment": "جراحی فوری"
    },
    "آسم": {
        "symptoms": ["تنگی نفس", "سرفه", "ویزینگ"],
        "treatment": "اسپری استنشاقی، اجتناب از محرک‌ها"
    },
    "برونشیت": {
        "symptoms": ["سرفه مداوم", "خستگی"],
        "treatment": "مایعات، استراحت، داروهای خلط‌آور"
    },
    "دیابت نوع دوم": {
        "symptoms": ["تشنگی زیاد", "خستگی", "تکرر ادرار"],
        "treatment": "رژیم غذایی مناسب، دارو، ورزش"
    }
}

#پنجره ايجاد
t = tk.Tk()
t.title("دکتر هوشمند")

# اندازه
w, h = 800, 600
sw, sh = t.winfo_screenwidth(), t.winfo_screenheight()
x, y = int((sw - w) / 2), int((sh - h) / 2)
t.geometry(f"{w}x{h}+{x}+{y}")

b_nazanin = ("B Nazanin", 20)

label = tk.Label(t, text="", font=b_nazanin, wraplength=750, justify="center")
label.pack(side="top", pady=20)

def type_label(text_to_type):
    label.config(text="")
    def type_text(i=0):
        if i < len(text_to_type):
            label.config(text=label.cget("text") + text_to_type[i])
            t.after(30, lambda: type_text(i + 1))
    type_text()

type_label("به دکتر هوشمند خوش آمدید")

entry = tk.Entry(t, font=("B Nazanin", 16), justify="right", width=50)
entry.pack(pady=20)

def send_message(event=None):
    user_text = entry.get().strip()
    cleaned = user_text.replace(" ", "")

    if "سلام" in cleaned:
        type_label("سلام! لطفاً علائم بیماری را وارد کنید.")
        entry.delete(0, "end")
        return

    best = None
    max_m = 0
    for disease, info in diseases.items():
        count = sum(s in user_text for s in info["symptoms"])
        if count > max_m:
            max_m = count
            best = disease

    if best and max_m > 0:
        s = ", ".join(diseases[best]["symptoms"])
        tmt = diseases[best]["treatment"]
        response = f"احتمال بیماری: {best}\nعلائم: {s}\nدرمان: {tmt}"
    else:
        response = "بیماری یافت نشد. لطفاً علائم بیشتری وارد کنید."

    type_label(response)
    entry.delete(0, "end")

tk.Button(t, text="ارسال", font=("B Nazanin", 16), bg="#229605", fg="white", command=send_message).pack(pady=10)

entry.bind("<Return>", send_message)

t.mainloop()
