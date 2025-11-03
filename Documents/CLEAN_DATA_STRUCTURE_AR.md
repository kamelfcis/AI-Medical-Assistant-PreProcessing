# 📁 هيكل مجلد البيانات النظيفة

## ✅ التحديث الجديد

تم تعديل جميع ملفات المعالجة المسبقة لحفظ البيانات النظيفة في مجلد منظم!

---

## 🗂️ الهيكل الجديد

بعد تشغيل ملفات المعالجة، سيتم إنشاء المجلدات التالية:

```
preprocessing/
│
├── clean_data/                              ← المجلد الرئيسي للبيانات النظيفة
│   │
│   ├── knee_osteoarthritis/                 ← بيانات التهاب مفصل الركبة
│   │   ├── summary.csv                      (ملخص عدد الصور في كل فئة)
│   │   └── analysis.png                     (الرسم البياني الشامل)
│   │
│   ├── disease_and_symptoms/                ← بيانات الأمراض والأعراض
│   │   ├── cleaned.csv                      (البيانات المعالجة)
│   │   ├── unique_symptoms.csv              (قائمة 131 عرض فريد)
│   │   ├── unique_diseases.csv              (قائمة 41 مرض فريد)
│   │   └── analysis.png                     (الرسم البياني الشامل)
│   │
│   ├── lower_back_pain/                     ← بيانات آلام أسفل الظهر
│   │   ├── cleaned.csv                      (310 عينة معالجة)
│   │   ├── statistics.csv                   (إحصائيات مفصلة)
│   │   └── analysis.png                     (الرسم البياني الشامل)
│   │
│   └── lumbar_spine_mri/                    ← بيانات الرنين المغناطيسي
│       ├── cleaned.csv                      (68 حالة معالجة)
│       ├── conditions_list.csv              (قائمة الحالات مع ICD-10)
│       └── analysis.png                     (الرسم البياني الشامل)
│
├── data/                                     ← البيانات الأصلية (لم تتغير)
├── preprocess_*.py                           ← ملفات المعالجة المحدثة
└── run_all_preprocessing.py                  ← ملف التشغيل الشامل
```

---

## 📊 محتويات كل مجلد

### 1️⃣ knee_osteoarthritis/

| الملف | الوصف | الحجم التقريبي |
|------|-------|----------------|
| `summary.csv` | ملخص توزيع الصور على الفئات (0-4) | صغير |
| `analysis.png` | رسم بياني شامل (4 أقسام) | 300 DPI |

**الاستخدام**: 
- `summary.csv` → لفهم توزيع البيانات قبل التدريب
- `analysis.png` → للعروض التقديمية والتقارير

---

### 2️⃣ disease_and_symptoms/

| الملف | الوصف | عدد السجلات |
|------|-------|-------------|
| `cleaned.csv` | جميع البيانات المعالجة | 4,920 سجل |
| `unique_symptoms.csv` | قائمة الأعراض الفريدة | 131 عرض |
| `unique_diseases.csv` | قائمة الأمراض الفريدة | 41 مرض |
| `analysis.png` | رسم بياني شامل | 300 DPI |

**الاستخدام**:
- `cleaned.csv` → للتدريب والاختبار
- `unique_symptoms.csv` → قائمة مرجعية للأعراض
- `unique_diseases.csv` → قائمة مرجعية للأمراض
- `analysis.png` → لفهم التوزيعات

---

### 3️⃣ lower_back_pain/

| الملف | الوصف | عدد السجلات |
|------|-------|-------------|
| `cleaned.csv` | البيانات الرقمية النظيفة | 310 عينة |
| `statistics.csv` | إحصائيات وصفية للميزات | 12 ميزة |
| `analysis.png` | رسم بياني شامل | 300 DPI |

**الاستخدام**:
- `cleaned.csv` → للتدريب والتنبؤ
- `statistics.csv` → لفهم نطاق القيم
- `analysis.png` → لتصور البيانات

---

### 4️⃣ lumbar_spine_mri/

| الملف | الوصف | عدد السجلات |
|------|-------|-------------|
| `cleaned.csv` | بيانات الحالات المرضية | 68 حالة |
| `conditions_list.csv` | قائمة الحالات مع رموز ICD-10 | 68 حالة |
| `analysis.png` | رسم بياني شامل | 300 DPI |

**الاستخدام**:
- `cleaned.csv` → للتحليل والإحصائيات
- `conditions_list.csv` → مرجع طبي
- `analysis.png` → للعروض والتقارير

---

## 🚀 كيفية الحصول على البيانات النظيفة

### الطريقة 1: تشغيل جميع الملفات دفعة واحدة (موصى به)

```bash
python run_all_preprocessing.py
```

**النتيجة**:
- سيتم إنشاء مجلد `clean_data/` تلقائياً
- جميع المجلدات الفرعية ستُنشأ
- جميع الملفات ستُحفظ في أماكنها الصحيحة

---

### الطريقة 2: تشغيل ملف واحد

```bash
# مثال: معالجة بيانات الركبة فقط
python preprocess_knee_osteoarthritis.py
```

**النتيجة**:
- سيتم إنشاء `clean_data/knee_osteoarthritis/`
- الملفات الخاصة بالركبة فقط ستُحفظ

---

## ✨ الميزات الجديدة

### ✅ تنظيم أفضل
- كل مجموعة بيانات في مجلد منفصل
- سهولة إيجاد الملفات
- لا تداخل بين البيانات

### ✅ أسماء موحدة
- `cleaned.csv` في كل مجلد للبيانات الرئيسية
- `analysis.png` في كل مجلد للرسوم البيانية
- `statistics.csv` أو `summary.csv` للإحصائيات

### ✅ إنشاء تلقائي
- المجلدات تُنشأ تلقائياً عند التشغيل
- لا حاجة لإنشائها يدوياً
- آمن من الأخطاء

---

## 📂 مقارنة: قبل وبعد

### ❌ قبل التحديث:

```
preprocessing/
├── knee_osteoarthritis_summary.csv
├── knee_osteoarthritis_analysis.png
├── disease_symptoms_cleaned.csv
├── unique_symptoms.csv
├── unique_diseases.csv
├── disease_symptoms_analysis.png
├── lower_back_pain_cleaned.csv
├── lower_back_pain_statistics.csv
├── lower_back_pain_analysis.png
├── lumbar_spine_mri_cleaned.csv
├── spine_conditions_list.csv
└── lumbar_spine_mri_analysis.png
```
❌ كل الملفات في مجلد واحد (فوضى!)

---

### ✅ بعد التحديث:

```
preprocessing/
└── clean_data/
    ├── knee_osteoarthritis/
    │   ├── summary.csv
    │   └── analysis.png
    │
    ├── disease_and_symptoms/
    │   ├── cleaned.csv
    │   ├── unique_symptoms.csv
    │   ├── unique_diseases.csv
    │   └── analysis.png
    │
    ├── lower_back_pain/
    │   ├── cleaned.csv
    │   ├── statistics.csv
    │   └── analysis.png
    │
    └── lumbar_spine_mri/
        ├── cleaned.csv
        ├── conditions_list.csv
        └── analysis.png
```
✅ منظم ومرتب!

---

## 💡 نصائح الاستخدام

### 1. الوصول للملفات

```python
import pandas as pd

# قراءة بيانات الأمراض
df = pd.read_csv('clean_data/disease_and_symptoms/cleaned.csv')

# قراءة بيانات الظهر
df_back = pd.read_csv('clean_data/lower_back_pain/cleaned.csv')
```

---

### 2. نسخ احتياطي

```bash
# نسخ المجلد بالكامل
cp -r clean_data clean_data_backup

# أو على Windows
xcopy clean_data clean_data_backup /E /I
```

---

### 3. المشاركة

يمكنك مشاركة مجلد `clean_data/` كاملاً مع الفريق:
- حجم صغير (ملفات CSV فقط)
- منظم ومرتب
- سهل الفهم

---

## 🔍 التحقق من البيانات

بعد التشغيل، تحقق من وجود المجلدات:

### على Windows (PowerShell):
```powershell
ls clean_data
```

### على Mac/Linux:
```bash
ls -la clean_data/
```

**يجب أن ترى**:
```
clean_data/
├── knee_osteoarthritis/
├── disease_and_symptoms/
├── lower_back_pain/
└── lumbar_spine_mri/
```

---

## 📊 إحصائيات الملفات

| المجلد | عدد الملفات | الحجم التقريبي |
|--------|-------------|----------------|
| knee_osteoarthritis | 2 | < 1 MB |
| disease_and_symptoms | 4 | < 2 MB |
| lower_back_pain | 3 | < 1 MB |
| lumbar_spine_mri | 3 | < 1 MB |
| **المجموع** | **12 ملف** | **< 5 MB** |

---

## 🎯 للمرحلة القادمة (بناء النماذج)

عند بناء نماذج AI، استخدم البيانات من `clean_data/`:

```python
# مثال: تحميل بيانات التدريب
import pandas as pd

# بيانات الأمراض
diseases_df = pd.read_csv('clean_data/disease_and_symptoms/cleaned.csv')

# بيانات آلام الظهر
back_pain_df = pd.read_csv('clean_data/lower_back_pain/cleaned.csv')

# قائمة الأعراض
symptoms = pd.read_csv('clean_data/disease_and_symptoms/unique_symptoms.csv')
```

---

## ⚠️ ملاحظات مهمة

### ✅ الملفات الأصلية آمنة
- مجلد `data/` لم يتأثر
- البيانات الأصلية محفوظة
- التعديلات فقط في `clean_data/`

### ✅ يمكنك إعادة التشغيل
- إذا حذفت `clean_data/`، يمكنك إعادة إنشائه
- فقط شغل ملفات المعالجة مرة أخرى
- الملفات ستُنشأ تلقائياً

### ✅ تحديث تلقائي
- كل مرة تشغل فيها المعالجة
- الملفات القديمة ستُستبدل
- المجلدات ستبقى منظمة

---

## 📞 أسئلة شائعة

### س: أين ذهبت الملفات القديمة؟

**ج**: الآن جميع الملفات في `clean_data/` مع مجلدات فرعية منظمة.

---

### س: هل أحتاج لإنشاء المجلدات يدوياً؟

**ج**: لا! الكود ينشئها تلقائياً عند التشغيل.

---

### س: ماذا لو شغلت الملف أكثر من مرة؟

**ج**: الملفات ستُحدّث، والمجلدات ستبقى منظمة.

---

### س: كيف أحذف كل البيانات النظيفة؟

**ج**: فقط احذف مجلد `clean_data/` كاملاً.

---

## 🎉 الخلاصة

✅ **البيانات الآن منظمة في مجلدات واضحة**  
✅ **كل مجموعة بيانات لها مجلد خاص**  
✅ **أسماء موحدة وسهلة الفهم**  
✅ **إنشاء تلقائي للمجلدات**  
✅ **سهولة المشاركة والاستخدام**  

---

**شغّل الآن**: `python run_all_preprocessing.py`

**ستحصل على**: مجلد `clean_data/` كامل ومنظم! 🎊

---

*تم التحديث: نوفمبر 2025*  
*مشروع تخرج 2025 - نظام تشخيص أمراض الجهاز العضلي الهيكلي*

