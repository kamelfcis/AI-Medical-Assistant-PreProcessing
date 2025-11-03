"""
ملف معالجة بيانات الأمراض والأعراض
Preprocessing script for Disease and Symptoms Dataset
"""

import os  # استيراد مكتبة نظام التشغيل للتعامل مع الملفات
import pandas as pd  # استيراد pandas لمعالجة البيانات
import numpy as np  # استيراد numpy للحسابات الرياضية
import matplotlib.pyplot as plt  # استيراد matplotlib للرسوم البيانية
import seaborn as sns  # استيراد seaborn للرسوم البيانية المتقدمة
from collections import Counter  # استيراد Counter للعد

# تعيين اللغة العربية للرسوم البيانية
plt.rcParams['font.family'] = 'DejaVu Sans'

def load_data():
    """
    دالة لتحميل البيانات من ملف CSV
    Function to load data from CSV file
    """
    print("=" * 50)
    print("تحميل بيانات الأمراض والأعراض")
    print("=" * 50)
    
    # قراءة ملف البيانات
    df = pd.read_csv('data/disease_and_symptoms/DiseaseAndSymptoms.csv')
    
    print(f"\nعدد الصفوف: {len(df)}")  # طباعة عدد الصفوف
    print(f"Number of rows: {len(df)}")
    
    print(f"\nعدد الأعمدة: {len(df.columns)}")  # طباعة عدد الأعمدة
    print(f"Number of columns: {len(df.columns)}")
    
    return df  # إرجاع البيانات


def clean_data(df):
    """
    دالة لتنظيف البيانات
    Function to clean the data
    """
    print("\n" + "=" * 50)
    print("تنظيف البيانات")
    print("=" * 50)
    
    # إنشاء نسخة من البيانات
    df_clean = df.copy()
    
    # عدد القيم المفقودة قبل التنظيف
    missing_before = df_clean.isnull().sum().sum()
    print(f"\nالقيم المفقودة قبل التنظيف: {missing_before}")
    print(f"Missing values before cleaning: {missing_before}")
    
    # استبدال القيم الفارغة بـ None
    df_clean = df_clean.fillna('')
    
    # إزالة المسافات الزائدة من الأعراض
    for col in df_clean.columns:
        if col != 'Disease':
            df_clean[col] = df_clean[col].str.strip()
    
    # عدد القيم المفقودة بعد التنظيف
    missing_after = df_clean.isnull().sum().sum()
    print(f"\nالقيم المفقودة بعد التنظيف: {missing_after}")
    print(f"Missing values after cleaning: {missing_after}")
    
    return df_clean  # إرجاع البيانات النظيفة


def analyze_data(df):
    """
    دالة لتحليل البيانات
    Function to analyze the data
    """
    print("\n" + "=" * 50)
    print("تحليل البيانات")
    print("=" * 50)
    
    # حساب عدد الأمراض الفريدة
    unique_diseases = df['Disease'].nunique()
    print(f"\nعدد الأمراض الفريدة: {unique_diseases}")
    print(f"Number of unique diseases: {unique_diseases}")
    
    # حساب توزيع الأمراض
    disease_counts = df['Disease'].value_counts()
    print(f"\nأكثر 5 أمراض شيوعاً:")
    print("Top 5 most common diseases:")
    print(disease_counts.head())
    
    # جمع جميع الأعراض
    all_symptoms = []
    symptom_columns = [col for col in df.columns if 'Symptom' in col]
    
    for col in symptom_columns:
        symptoms = df[col].dropna()
        symptoms = symptoms[symptoms != '']
        all_symptoms.extend(symptoms.tolist())
    
    # حساب الأعراض الأكثر شيوعاً
    symptom_counter = Counter(all_symptoms)
    print(f"\nعدد الأعراض الفريدة: {len(symptom_counter)}")
    print(f"Number of unique symptoms: {len(symptom_counter)}")
    
    print(f"\nأكثر 10 أعراض شيوعاً:")
    print("Top 10 most common symptoms:")
    for symptom, count in symptom_counter.most_common(10):
        print(f"  {symptom}: {count}")
    
    return disease_counts, symptom_counter  # إرجاع النتائج


def create_visualizations(df, disease_counts, symptom_counter):
    """
    دالة لإنشاء الرسوم البيانية
    Function to create visualizations
    """
    print("\n" + "=" * 50)
    print("إنشاء الرسوم البيانية")
    print("=" * 50)
    
    # إنشاء figure بأربعة subplots
    fig = plt.figure(figsize=(16, 12))
    
    # الرسم البياني 1: توزيع الأمراض (أعلى 15 مرض)
    ax1 = plt.subplot(2, 2, 1)
    top_diseases = disease_counts.head(15)
    bars1 = ax1.barh(range(len(top_diseases)), top_diseases.values, color='#FF6B6B')
    ax1.set_yticks(range(len(top_diseases)))
    ax1.set_yticklabels(top_diseases.index, fontsize=9)
    ax1.set_xlabel('Count (العدد)', fontsize=11)
    ax1.set_title('Top 15 Diseases Distribution\nتوزيع أعلى 15 مرض', fontsize=12, fontweight='bold')
    ax1.invert_yaxis()
    ax1.grid(axis='x', alpha=0.3)
    
    # إضافة القيم على الأعمدة
    for i, v in enumerate(top_diseases.values):
        ax1.text(v, i, f' {v}', va='center', fontsize=8)
    
    # الرسم البياني 2: توزيع الأعراض (أعلى 15 عرض)
    ax2 = plt.subplot(2, 2, 2)
    top_symptoms = dict(symptom_counter.most_common(15))
    bars2 = ax2.barh(range(len(top_symptoms)), list(top_symptoms.values()), color='#4ECDC4')
    ax2.set_yticks(range(len(top_symptoms)))
    ax2.set_yticklabels(list(top_symptoms.keys()), fontsize=9)
    ax2.set_xlabel('Frequency (التكرار)', fontsize=11)
    ax2.set_title('Top 15 Symptoms Frequency\nتكرار أعلى 15 عرض', fontsize=12, fontweight='bold')
    ax2.invert_yaxis()
    ax2.grid(axis='x', alpha=0.3)
    
    # إضافة القيم على الأعمدة
    for i, v in enumerate(list(top_symptoms.values())):
        ax2.text(v, i, f' {v}', va='center', fontsize=8)
    
    # الرسم البياني 3: عدد الأعراض لكل مرض
    ax3 = plt.subplot(2, 2, 3)
    
    # حساب عدد الأعراض لكل صف
    symptom_columns = [col for col in df.columns if 'Symptom' in col]
    symptoms_per_row = []
    
    for idx, row in df.iterrows():
        count = 0
        for col in symptom_columns:
            if pd.notna(row[col]) and row[col] != '':
                count += 1
        symptoms_per_row.append(count)
    
    # رسم histogram
    ax3.hist(symptoms_per_row, bins=range(1, max(symptoms_per_row)+2), 
            color='#45B7D1', edgecolor='black', alpha=0.7)
    ax3.set_xlabel('Number of Symptoms (عدد الأعراض)', fontsize=11)
    ax3.set_ylabel('Frequency (التكرار)', fontsize=11)
    ax3.set_title('Distribution of Symptoms per Disease\nتوزيع عدد الأعراض لكل مرض', 
                 fontsize=12, fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)
    
    # الرسم البياني 4: إحصائيات عامة
    ax4 = plt.subplot(2, 2, 4)
    ax4.axis('off')
    
    # حساب الإحصائيات
    total_diseases = len(df)
    unique_diseases = df['Disease'].nunique()
    unique_symptoms = len(symptom_counter)
    avg_symptoms = np.mean(symptoms_per_row)
    
    # نص الإحصائيات
    stats_text = f"""
    إحصائيات البيانات (Data Statistics):
    
    إجمالي السجلات: {total_diseases:,}
    Total Records: {total_diseases:,}
    
    عدد الأمراض الفريدة: {unique_diseases}
    Unique Diseases: {unique_diseases}
    
    عدد الأعراض الفريدة: {unique_symptoms}
    Unique Symptoms: {unique_symptoms}
    
    متوسط الأعراض لكل مرض: {avg_symptoms:.2f}
    Average Symptoms per Disease: {avg_symptoms:.2f}
    
    الحد الأدنى للأعراض: {min(symptoms_per_row)}
    Minimum Symptoms: {min(symptoms_per_row)}
    
    الحد الأقصى للأعراض: {max(symptoms_per_row)}
    Maximum Symptoms: {max(symptoms_per_row)}
    """
    
    ax4.text(0.1, 0.5, stats_text, fontsize=11, 
            verticalalignment='center', family='monospace',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.suptitle('Disease and Symptoms Dataset Analysis\nتحليل بيانات الأمراض والأعراض', 
                fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # حفظ الرسم في مجلد البيانات النظيفة
    output_dir = 'clean_data/disease_and_symptoms'
    os.makedirs(output_dir, exist_ok=True)  # التأكد من وجود المجلد
    output_path = os.path.join(output_dir, 'analysis.png')
    
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nتم حفظ الرسم البياني في: {output_path}")
    plt.show()


def save_processed_data(df):
    """
    دالة لحفظ البيانات المعالجة
    Function to save processed data
    """
    print("\n" + "=" * 50)
    print("حفظ البيانات المعالجة")
    print("=" * 50)
    
    # إنشاء مجلد البيانات النظيفة
    output_dir = 'clean_data/disease_and_symptoms'
    os.makedirs(output_dir, exist_ok=True)  # إنشاء المجلد إذا لم يكن موجوداً
    
    # حفظ البيانات النظيفة
    output_path = os.path.join(output_dir, 'cleaned.csv')
    df.to_csv(output_path, index=False)
    print(f"\nتم حفظ البيانات في: {output_path}")
    
    # إنشاء ملف للأعراض الفريدة
    all_symptoms = set()
    symptom_columns = [col for col in df.columns if 'Symptom' in col]
    
    for col in symptom_columns:
        symptoms = df[col].dropna()
        symptoms = symptoms[symptoms != '']
        all_symptoms.update(symptoms.tolist())
    
    # حفظ قائمة الأعراض
    symptoms_df = pd.DataFrame({'Symptom': sorted(all_symptoms)})
    symptoms_path = os.path.join(output_dir, 'unique_symptoms.csv')
    symptoms_df.to_csv(symptoms_path, index=False)
    print(f"تم حفظ قائمة الأعراض في: {symptoms_path}")
    
    # حفظ قائمة الأمراض
    diseases_df = pd.DataFrame({'Disease': sorted(df['Disease'].unique())})
    diseases_path = os.path.join(output_dir, 'unique_diseases.csv')
    diseases_df.to_csv(diseases_path, index=False)
    print(f"تم حفظ قائمة الأمراض في: {diseases_path}")


def main():
    """
    الدالة الرئيسية
    Main function
    """
    print("بدء معالجة بيانات الأمراض والأعراض")
    print("Starting Disease and Symptoms Data Preprocessing")
    print("=" * 50)
    
    # تحميل البيانات
    df = load_data()
    
    # تنظيف البيانات
    df_clean = clean_data(df)
    
    # تحليل البيانات
    disease_counts, symptom_counter = analyze_data(df_clean)
    
    # إنشاء الرسوم البيانية
    create_visualizations(df_clean, disease_counts, symptom_counter)
    
    # حفظ البيانات المعالجة
    save_processed_data(df_clean)
    
    print("\n" + "=" * 50)
    print("اكتملت المعالجة المسبقة بنجاح!")
    print("Preprocessing completed successfully!")
    print("=" * 50)


# تشغيل البرنامج
if __name__ == "__main__":
    main()

