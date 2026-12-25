<div dir="rtl">

# تمرین‌های یادگیری ماشین (از صفر)

**وضعیت:** در حال پیشرفت  |  **تاریخ:** دسامبر ۲۰۲۶  |  **نوع:** پروژه شخصی

## خلاصه

پیاده‌سازی مدل‌های پایه یادگیری ماشین از صفر با Python و NumPy (**بدون `scikit-learn`** و **صرفاً فایل‌های خام `.py` بدون نوت‌بوک**)، به‌همراه پوشه‌های خالی `TODO` برای الگوریتم‌های سنگین‌تر.

## ابزارها

Python, NumPy

## نتایج کلیدی

**۲۰ مدل سبک** در ۵ خانواده (رگرسیون، طبقه‌بندی، خوشه‌بندی، شبکه‌های عصبی CPU و بهینه‌سازی) پیاده‌سازی و با `run_all.py` تست شدند (به‌همراه **۱۴ پوشه `TODO`** برای ادامه مسیر). همگرایی XOR در MLP با پس‌انتشار دستی (**100%**)، برازش قوی رگرسیون‌ها (Multi-Linear **R²=0.96**، Ridge **R²=0.96**) و دقت بالای طبقه‌بندها (**97.5%** در KNN و **100.0%** در Random Forest) تأیید شد.

![preview](images/preview.png)

> *توجه: برچسب‌های داخل تصویر نمودار به زبان انگلیسی هستند تا در رندر Matplotlib بهم‌ریختگی حروف رخ ندهد.*

## فایل‌ها

- `from_scratch/regression/` : ۷ مدل رگرسیون
- `from_scratch/classification/` : ۴ طبقه‌بند + پوشه‌های `*_todo/`
- `from_scratch/clustering/` : ۳ الگوریتم خوشه‌بندی + `hierarchical_todo/`
- `from_scratch/neural_networks/` : ۳ نمونه اولیه شبکه عصبی (Perceptron، MLP + Backprop، Adam) + پوشه‌های `*_todo/`
- `from_scratch/optimization/` : ۳ الگوریتم بهینه‌سازی (Batch GD، SGD، Newton's Method) + پوشه‌های `*_todo/`
- `run_all.py` : اجرای تست سریع همه ۲۰ مدل
- `images/preview.png` : نمودار خلاصه نتایج

## پیشرفت

- **رگرسیون (۷ از ۷ انجام‌شده):** Simple Linear، Multiple Linear، Polynomial، Ridge، Lasso، Elastic Net، Logistic
- **طبقه‌بندی (۴ انجام‌شده / ۴ TODO):** KNN، Gaussian NB، Decision Tree، Random Forest — TODO: SVM، Gradient Boosting، AdaBoost، XGBoost
- **خوشه‌بندی و کاهش بعد (۳ انجام‌شده / ۲ TODO):** K-Means، K-Means++، DBSCAN — TODO: Hierarchical، Dimensionality Reduction
- **شبکه‌های عصبی CPU (۳ انجام‌شده / ۶ TODO):** Perceptron، MLP + Backpropagation، Adam — TODO: Momentum، RMSProp، CNN، RNN، GRU، Transformer
- **بهینه‌سازی (۳ انجام‌شده / ۲ TODO):** Batch GD، SGD، Newton's Method — TODO: Coordinate Descent، Genetic Algorithms

## نحوه اجرا

```bash
pip install numpy matplotlib
python run_all.py
```

## یادداشت‌های یادگیری

- شروع با حل تحلیلی OLS باعث شد تفاوت Ridge (عدم جریمه بایاس با `I[0,0]=0`) و ساب‌گرادیان Lasso خیلی سریع جا بیفتد.
- پیاده‌سازی K-Means++ نشان داد وزن‌دهی بر اساس مجذور فاصله چطور مشکل انتخاب تصادفی مراکز را کم می‌کند.
- نوشتن پس‌انتشار خطای XOR در ۲۵ خط NumPy دقیقاً نشان داد فریمورک‌های یادگیری عمیق پشت صحنه چه می‌کنند.

## مفروضات و محدودیت‌ها

- صرفاً فایل‌های خام `.py` — بدون نوت‌بوک و **بدون استفاده از `scikit-learn`**.
- تست‌های `run_all.py` از داده‌های مصنوعی کوچک داخلی برای بررسی درستی و همگرایی استفاده می‌کنند.
- الگوریتم‌های سنگین‌تر عمداً به‌صورت پوشه‌های خالی `*_todo/` برای تکمیل مرحله‌ای قرار گرفته‌اند.

## آنچه یاد گرفتم

اینکه کتابخانه‌های یادگیری ماشین پشت صحنه دقیقاً چه می‌کنند: حل ماتریسی، جریمه‌های L1/L2، تقسیم Gini، صف همسایگی، قاعده زنجیره‌ای گرادیان و تنظیم تطبیقی گام.

</div>
