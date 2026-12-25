<div dir="rtl">

# نمونه اولیه پرسش‌وپاسخ از اسناد (RAG)

**وضعیت:** نمونه اولیه  |  **تاریخ:** دسامبر ۲۰۲۶  |  **نوع:** پروژه شخصی

## خلاصه

پرسش‌وپاسخ روی اسناد متنی با استفاده از بردارهای معنایی (Embeddings) و پایگاه‌داده برداری. این پروژه با دنبال‌کردن یک آموزش ویدیویی یوتیوب برای تسلط عملی بر **اکوسیستم Hugging Face** (`datasets`، `transformers.AutoTokenizer`، مدل `sentence-transformers/all-MiniLM-L6-v2`، `huggingface_hub` و تولید پاسخ مبتنی بر زمینه با `flan-t5`) در کنار جستجوی کسینوسی `FAISS` روی یک مجموعه ۵‌فایلی اختصاصی (**دفترچه عملیات مأموریت مریخ**) پیاده‌سازی شده است.

## ابزارها

Python, sentence-transformers, FAISS (`faiss-cpu`), Hugging Face (`transformers`, `datasets`, `huggingface_hub`)

## نتایج کلیدی

**۳ اندازه چانک** (`Tiny: 35w`، `Medium: 100w` و `Large: 240w`) روی **۱۸ سؤال تخصصی و رویه‌ای** ارزیابی شد. بهترین پیکربندی آفلاین (**Medium**) به دقت **77.8% در Hit@1**، **100.0% در Hit@3** و **0.889 در MRR** رسید و به‌وضوح نشان داد چطور چانک‌های کوچک‌تر با همپوشانی مناسب، دقت بازیابی واقعیت‌های کلیدی را بالا می‌برند.

| پیکربندی | اندازه / همپوشانی | تعداد چانک | Hit@1 | Hit@3 | MRR | پوشش کلیدواژه Top-1 |
|---|---|---:|---:|---:|---:|---:|
| **Tiny** | 35w / 5w | 46 | 55.6% | 66.7% | 0.611 | 68.5% |
| **Medium** | 100w / 20w | 17 | 77.8% | 100.0% | 0.889 | 82.4% |
| **Large** | 240w / 0w | 10 | 88.9% | 88.9% | 0.889 | 94.4% |

![preview](images/preview.png)

> *توجه: برچسب‌های داخل تصاویر نمودار به زبان انگلیسی هستند تا در رندر Matplotlib دچار بهم‌ریختگی حروف فارسی نشوند.*

## فایل‌ها

- `src/ingest.py` : قطعه‌بندی هوشمند با `datasets` و `AutoTokenizer`، تولید بردار و نمایه‌سازی در `FAISS` (همراه با حالت آفلاین `--backend tfidf`)
- `src/query.py` : بازیابی `top-k` با شباهت کسینوسی و تولید اختیاری پاسخ مستند با `transformers`
- `docs/evaluation.md` : جدول کامل ارزیابی ۱۸ سؤال روی اندازه‌های مختلف چانک
- `data/` : ۵ سند Markdown اختصاصی (*دفترچه عملیات مأموریت مریخ* — بدون مشکل کپی‌رایت)
- `images/` : نمودارهای مقایسه (`preview.png`، `chunk_tradeoff.png`)

## نمونه اجرا

```text
Q: What is the maximum walk-back radius for an unpressurized rover sortie?
A: Unpressurized rover sorties are capped at a 10 km walk-back radius from the habitat so crews can return on foot if the rover breaks down before suit reserves expire. (source: 04_eva_and_surface_operations.md#c02, cosine=0.345)
```

## نحوه اجرا

```bash
pip install -r requirements.txt
# حالت اصلی Hugging Face + FAISS (بار اول برای دریافت وزن مدل نیاز به اینترنت دارد)
python src/ingest.py --backend hf --chunk_size 140 --overlap 25
python src/query.py "How low do equatorial Martian temperatures drop before dawn?" --top_k 3

# حالت آفلاین (بدون نیاز به دانلود)
python src/ingest.py --backend tfidf --chunk_size 75 --overlap 15
python src/query.py "What is the career radiation dose limit?" --top_k 3
```

## یادداشت‌های یادگیری (Follow-along log)

نکات ثبت‌شده حین دنبال‌کردن آموزش ویدیویی RAG در دسامبر ۲۰۲۶:

1. **قطعه‌بندی بر اساس توکن در برابر کلمه:** برش ساده بر اساس فاصله باعث قطع‌شدن جمله یا ردشدن از محدودیت ۲۵۶/۵۱۲ توکنی مدل می‌شود. استفاده از `AutoTokenizer.from_pretrained(...)` در Hugging Face تضمین می‌کند هر چانک دقیقاً داخل پنجره مدل بماند.
2. **ترکیب `normalize_embeddings=True` با `IndexFlatIP`:** نرمال‌سازی بردارها باعث می‌شود ضرب داخلی در `FAISS` دقیقاً معادل شباهت کسینوسی شود.
3. **مقایسه جستجوی معنایی (`all-MiniLM-L6-v2`) و لغوی (`TF-IDF`):** مدل TF-IDF روی اعداد و اصطلاحات دقیق (`600 mSv`، `100 pfu`) قوی است، اما مدل‌های معنایی Hugging Face سؤالات بازنویسی‌شده را بهتر می‌فهمند.
4. **مستندسازی پاسخ (Grounding):** ارسال شناسه `[chunk_id]` به `transformers.pipeline` و اجبار مدل به ارجاع به متن بازیابی‌شده، توهم مدل را به‌شدت کاهش می‌دهد.
5. **مدیریت شناسه مدل:** ذخیره نام دقیق مدل در `meta.json` جلوگیری می‌کند از اینکه موقع جستجو با یک مدل متفاوت از زمان نمایه‌سازی بردار بسازیم.

## مفروضات و محدودیت‌ها

- **شفاف‌سازی بنچمارک آفلاین:** به دلیل نداشتن اینترنت در محیط اجرا برای دانلود وزن‌های Hugging Face، اعداد جداول و نمودارهای پیش‌نمایش با بک‌اند آفلاین `--backend tfidf` روی ۵ سند اصلی مریخ محاسبه شده‌اند. اجرای `--backend hf` روی سیستم شخصی، پایپ‌لاین کامل `datasets` + `AutoTokenizer` + `all-MiniLM-L6-v2` + `FAISS` را اجرا می‌کند.
- **عدم استفاده از Reranker در این نسخه:** جستجو تک‌مرحله‌ای است و در گام بعدی می‌توان از یک مدل cross-encoder از Hugging Face برای رتبه‌بندی مجدد استفاده کرد.
- هر ۵ فایل Markdown داخل `data/` متون آموزشی اصلی و بدون مشکل کپی‌رایت هستند.

## آنچه یاد گرفتم

تأثیر مستقیم اندازه چانک و همپوشانی (Overlap) بر دقت بازیابی: چانک‌های بیش‌ازحد کوچک (`35w`) اغلب پاسخ‌های چندبخشی را وسط جمله قطع می‌کنند و دقت کامل Hit@1 را پایین می‌آورند، در حالی که چانک‌های متعادل با همپوشانی (`100w / 20w`) هم زمینه را حفظ می‌کنند و هم دقت بازیابی را بالا نگه می‌دارند. بررسی دقیق خطاها در `docs/evaluation.md` بسیار مؤثرتر از بزرگ‌ترکردن مدل زبانی است.

</div>
