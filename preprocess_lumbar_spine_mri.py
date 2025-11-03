"""
ملف معالجة بيانات التصوير بالرنين المغناطيسي للعمود الفقري القطني
Preprocessing script for Lumbar Spine MRI Dataset
"""

import os  # استيراد مكتبة نظام التشغيل
import pandas as pd  # استيراد pandas لمعالجة البيانات
import numpy as np  # استيراد numpy للحسابات الرياضية
import matplotlib.pyplot as plt  # استيراد matplotlib للرسوم البيانية
import seaborn as sns  # استيراد seaborn للرسوم البيانية المتقدمة
from PIL import Image  # استيراد PIL لمعالجة الصور

# تعيين اللغة العربية للرسوم البيانية
plt.rcParams['font.family'] = 'DejaVu Sans'

def load_data():
    """
    دالة لتحميل البيانات من ملف CSV
    Function to load data from CSV file
    """
    print("=" * 50)
    print("تحميل بيانات التصوير بالرنين المغناطيسي")
    print("=" * 50)
    
    # قراءة ملف البيانات
    df = pd.read_csv('data/lumbar_spine_mri/Spine_MRI_conditions.csv')
    
    print(f"\nعدد الصفوف: {len(df)}")  # طباعة عدد الصفوف
    print(f"Number of rows: {len(df)}")
    
    print(f"\nعدد الأعمدة: {len(df.columns)}")  # طباعة عدد الأعمدة
    print(f"Number of columns: {len(df.columns)}")
    
    print(f"\nأسماء الأعمدة:")
    print("Column names:")
    print(df.columns.tolist())
    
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
    
    # إزالة الصفوف التي تحتوي على قيم مفقودة
    df_clean = df_clean.dropna()
    
    # تنظيف قيم الأعمدة الرقمية
    if 'Total number of MRI & CT studies' in df_clean.columns:
        # إزالة الفواصل من الأرقام وتحويلها إلى أرقام
        df_clean['Total number of MRI & CT studies'] = df_clean['Total number of MRI & CT studies'].astype(str).str.replace(',', '')
        df_clean['Total number of MRI & CT studies'] = pd.to_numeric(df_clean['Total number of MRI & CT studies'], errors='coerce')
    
    # إزالة الصفوف التي تحتوي على قيم غير صحيحة بعد التحويل
    df_clean = df_clean.dropna()
    
    # عدد القيم المفقودة بعد التنظيف
    missing_after = df_clean.isnull().sum().sum()
    print(f"\nالقيم المفقودة بعد التنظيف: {missing_after}")
    print(f"Missing values after cleaning: {missing_after}")
    
    print(f"\nعدد الصفوف بعد التنظيف: {len(df_clean)}")
    print(f"Number of rows after cleaning: {len(df_clean)}")
    
    return df_clean  # إرجاع البيانات النظيفة


def analyze_data(df):
    """
    دالة لتحليل البيانات
    Function to analyze the data
    """
    print("\n" + "=" * 50)
    print("تحليل البيانات")
    print("=" * 50)
    
    # حساب عدد الحالات المرضية الفريدة
    unique_conditions = df['Nosology'].nunique()
    print(f"\nعدد الحالات المرضية الفريدة: {unique_conditions}")
    print(f"Number of unique conditions: {unique_conditions}")
    
    # حساب عدد رموز ICD-10 الفريدة
    unique_icd = df['ICD-10 code'].nunique()
    print(f"\nعدد رموز ICD-10 الفريدة: {unique_icd}")
    print(f"Number of unique ICD-10 codes: {unique_icd}")
    
    # أكثر الحالات شيوعاً
    if 'Total number of MRI & CT studies' in df.columns:
        top_conditions = df.nlargest(10, 'Total number of MRI & CT studies')[['Nosology', 'Total number of MRI & CT studies']]
        print(f"\nأكثر 10 حالات شيوعاً:")
        print("Top 10 most common conditions:")
        print(top_conditions.to_string(index=False))
    
    return df  # إرجاع البيانات


def analyze_mri_images():
    """
    دالة لتحليل صور الرنين المغناطيسي
    Function to analyze MRI images
    """
    print("\n" + "=" * 50)
    print("تحليل صور الرنين المغناطيسي")
    print("=" * 50)
    
    # مسار مجلد الصور
    mri_path = 'data/lumbar_spine_mri/ST000001'
    
    if not os.path.exists(mri_path):
        print("مجلد الصور غير موجود")
        return None
    
    # إحصائيات الصور
    series_info = {}
    total_images = 0
    
    # التكرار على المجلدات الفرعية
    for series_folder in os.listdir(mri_path):
        series_path = os.path.join(mri_path, series_folder)
        
        if os.path.isdir(series_path):
            # حساب عدد الصور
            jpg_count = len([f for f in os.listdir(series_path) if f.endswith('.jpg')])
            dcm_count = len([f for f in os.listdir(series_path) if f.endswith('.dcm')])
            
            series_info[series_folder] = {
                'jpg_count': jpg_count,
                'dcm_count': dcm_count
            }
            
            total_images += jpg_count
            
            print(f"\n{series_folder}:")
            print(f"  صور JPG: {jpg_count}")
            print(f"  ملفات DICOM: {dcm_count}")
    
    print(f"\nإجمالي صور JPG: {total_images}")
    
    return series_info  # إرجاع المعلومات


def create_visualizations(df, series_info):
    """
    دالة لإنشاء الرسوم البيانية
    Function to create visualizations
    """
    print("\n" + "=" * 50)
    print("إنشاء الرسوم البيانية")
    print("=" * 50)
    
    # إنشاء figure
    fig = plt.figure(figsize=(16, 12))
    
    # الرسم البياني 1: أكثر 15 حالة شيوعاً
    ax1 = plt.subplot(2, 2, 1)
    
    if 'Total number of MRI & CT studies' in df.columns:
        top_15 = df.nlargest(15, 'Total number of MRI & CT studies')
        
        bars = ax1.barh(range(len(top_15)), top_15['Total number of MRI & CT studies'].values, 
                       color='#FF6B6B')
        ax1.set_yticks(range(len(top_15)))
        ax1.set_yticklabels(top_15['Nosology'].values, fontsize=8)
        ax1.set_xlabel('Number of Studies (عدد الدراسات)', fontsize=11)
        ax1.set_title('Top 15 Most Common Conditions\nأكثر 15 حالة شيوعاً', 
                     fontsize=12, fontweight='bold')
        ax1.invert_yaxis()
        ax1.grid(axis='x', alpha=0.3)
        
        # إضافة القيم
        for i, v in enumerate(top_15['Total number of MRI & CT studies'].values):
            ax1.text(v, i, f' {int(v):,}', va='center', fontsize=7)
    
    # الرسم البياني 2: توزيع رموز ICD-10
    ax2 = plt.subplot(2, 2, 2)
    
    icd_counts = df['ICD-10 code'].value_counts().head(10)
    bars2 = ax2.bar(range(len(icd_counts)), icd_counts.values, color='#4ECDC4')
    ax2.set_xticks(range(len(icd_counts)))
    ax2.set_xticklabels(icd_counts.index, rotation=45, ha='right', fontsize=9)
    ax2.set_ylabel('Frequency (التكرار)', fontsize=11)
    ax2.set_title('Top 10 ICD-10 Codes Distribution\nتوزيع أكثر 10 رموز ICD-10', 
                 fontsize=12, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    # إضافة القيم
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}', ha='center', va='bottom', fontsize=8)
    
    # الرسم البياني 3: توزيع صور MRI في السلاسل
    ax3 = plt.subplot(2, 2, 3)
    
    if series_info:
        series_names = list(series_info.keys())
        jpg_counts = [series_info[s]['jpg_count'] for s in series_names]
        
        bars3 = ax3.bar(series_names, jpg_counts, color='#45B7D1')
        ax3.set_xlabel('Series (السلسلة)', fontsize=11)
        ax3.set_ylabel('Number of Images (عدد الصور)', fontsize=11)
        ax3.set_title('MRI Images per Series\nعدد صور الرنين المغناطيسي لكل سلسلة', 
                     fontsize=12, fontweight='bold')
        ax3.grid(axis='y', alpha=0.3)
        
        # إضافة القيم
        for bar in bars3:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontsize=9)
    
    # الرسم البياني 4: إحصائيات عامة
    ax4 = plt.subplot(2, 2, 4)
    ax4.axis('off')
    
    # حساب الإحصائيات
    total_conditions = len(df)
    unique_nosology = df['Nosology'].nunique()
    unique_icd = df['ICD-10 code'].nunique()
    
    if 'Total number of MRI & CT studies' in df.columns:
        total_studies = df['Total number of MRI & CT studies'].sum()
        avg_studies = df['Total number of MRI & CT studies'].mean()
    else:
        total_studies = 0
        avg_studies = 0
    
    total_mri_images = sum([series_info[s]['jpg_count'] for s in series_info]) if series_info else 0
    total_dicom = sum([series_info[s]['dcm_count'] for s in series_info]) if series_info else 0
    
    # نص الإحصائيات
    stats_text = f"""
    إحصائيات البيانات (Data Statistics):
    
    عدد الحالات المرضية: {total_conditions}
    Number of Conditions: {total_conditions}
    
    عدد الأمراض الفريدة: {unique_nosology}
    Unique Diseases: {unique_nosology}
    
    عدد رموز ICD-10: {unique_icd}
    ICD-10 Codes: {unique_icd}
    
    إجمالي الدراسات: {int(total_studies):,}
    Total Studies: {int(total_studies):,}
    
    متوسط الدراسات: {int(avg_studies):,}
    Average Studies: {int(avg_studies):,}
    
    صور MRI المتاحة: {total_mri_images}
    Available MRI Images: {total_mri_images}
    
    ملفات DICOM: {total_dicom}
    DICOM Files: {total_dicom}
    """
    
    ax4.text(0.1, 0.5, stats_text, fontsize=10, 
            verticalalignment='center', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.5))
    
    plt.suptitle('Lumbar Spine MRI Dataset Analysis\nتحليل بيانات الرنين المغناطيسي للعمود الفقري', 
                fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # حفظ الرسم في مجلد البيانات النظيفة
    output_dir = 'clean_data/lumbar_spine_mri'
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
    output_dir = 'clean_data/lumbar_spine_mri'
    os.makedirs(output_dir, exist_ok=True)  # إنشاء المجلد إذا لم يكن موجوداً
    
    # حفظ البيانات النظيفة
    output_path = os.path.join(output_dir, 'cleaned.csv')
    df.to_csv(output_path, index=False)
    print(f"\nتم حفظ البيانات في: {output_path}")
    
    # حفظ قائمة الحالات المرضية
    conditions_df = df[['Nosology', 'ICD-10 code']].drop_duplicates()
    conditions_path = os.path.join(output_dir, 'conditions_list.csv')
    conditions_df.to_csv(conditions_path, index=False)
    print(f"تم حفظ قائمة الحالات في: {conditions_path}")


def main():
    """
    الدالة الرئيسية
    Main function
    """
    print("بدء معالجة بيانات الرنين المغناطيسي للعمود الفقري")
    print("Starting Lumbar Spine MRI Data Preprocessing")
    print("=" * 50)
    
    # تحميل البيانات
    df = load_data()
    
    # تنظيف البيانات
    df_clean = clean_data(df)
    
    # تحليل البيانات
    df_analyzed = analyze_data(df_clean)
    
    # تحليل صور MRI
    series_info = analyze_mri_images()
    
    # إنشاء الرسوم البيانية
    create_visualizations(df_clean, series_info)
    
    # حفظ البيانات المعالجة
    save_processed_data(df_clean)
    
    print("\n" + "=" * 50)
    print("اكتملت المعالجة المسبقة بنجاح!")
    print("Preprocessing completed successfully!")
    print("=" * 50)


# تشغيل البرنامج
if __name__ == "__main__":
    main()

