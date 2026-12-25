<div dir="rtl" lang="fa">

# راهنمای مدل داده و چیدمان Power BI

## ۱. روابط مدل ستاره‌ای (Star Schema)

فایل‌های CSV را از پوشه `data/` وارد کرده و روابط **یک‌به‌چند (`1:*`)** زیر را تعریف کنید:

- `dim_date[date_key]` → `fact_sales[date_key]` *(جدول `dim_date` را به‌عنوان Date Table تنظیم کنید)*
- `dim_date[date_key]` → `fact_opex[date_key]`
- `dim_region[region_id]` → `fact_sales[region_id]`
- `dim_region[region_id]` → `fact_opex[region_id]`
- `dim_channel[channel_id]` → `fact_sales[channel_id]`
- `dim_product[product_id]` → `fact_sales[product_id]`

## ۲. نقشه چیدمان صفحه اصلی (نسبت ۱۶:۹)

- **نوار فیلتر بالا:** اسلایسر سال (`2025`, `2026`)، منطقه و کانال فروش.
- **ردیف ۱ — ۵ کارت KPI:** کل درآمد (`$5.48M`, `+11.6% YoY`)، حاشیه سود ناخالص (`49.6%`)، سود عملیاتی (`$901.9K`, `+25.0% YoY`)، حاشیه EBIT (`16.5%`) و میانگین ارزش سفارش (`$264.87`).
- **ردیف ۲ — چپ (۶۰٪):** نمودار خطی/ستونی روند ماهانه درآمد ۲۰۲۵ در برابر ۲۰۲۶.
- **ردیف ۲ — راست (۴۰٪):** نمودار میله‌ای افقی درآمد ۲۰۲۶ به تفکیک منطقه (North America `$1.93M`، Europe `$1.52M`، Asia-Pacific `$1.23M`، Middle East `$0.80M`).
- **ردیف ۳:** سهم و حاشیه سود کانال‌های فروش، درآمد بر اساس دسته‌بندی محصول و جدول انحراف OpEx واقعی در برابر بودجه.

</div>
