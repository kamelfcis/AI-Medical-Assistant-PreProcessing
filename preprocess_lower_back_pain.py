"""
ملف معالجة بيانات آلام أسفل الظهر
Preprocessing script for Lower Back Pain Dataset
"""

import os  # استيراد مكتبة نظام التشغيل للتعامل مع الملفات
import pandas as pd  # استيراد pandas لمعالجة البيانات
import numpy as np  # استيراد numpy للحسابات الرياضية
import matplotlib.pyplot as plt  # استيراد matplotlib للرسوم البيانية
import seaborn as sns  # استيراد seaborn للرسوم البيانية المتقدمة

# تعيين اللغة العربية للرسوم البيانية
plt.rcParams['font.family'] = 'DejaVu Sans'

def load_data():
    """
    دالة لتحميل البيانات من ملف CSV
    Function to load data from CSV file
    """
    print("=" * 50)
    print("تحميل بيانات آلام أسفل الظهر")
    print("=" * 50)
    
    # قراءة ملف البيانات
    df = pd.read_csv('data/lower_back_pain/Dataset_spine.csv')
    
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
    
    # حذف الأعمدة التي تحتوي على معلومات وصفية فقط (الأعمدة الفارغة أو النصية)
    # العمود الأخير يحتوي على تعليقات
    df_clean = df_clean.iloc[:, :-1]  # إزالة العمود الأخير
    
    # إزالة الصفوف التي تحتوي على نصوص وصفية
    df_clean = df_clean[df_clean['Class_att'].isin(['Normal', 'Abnormal'])]
    
    # تحويل القيم الرقمية
    for col in df_clean.columns:
        if col != 'Class_att':
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
    
    # إزالة الصفوف التي تحتوي على قيم مفقودة
    missing_before = df_clean.isnull().sum().sum()
    print(f"\nالقيم المفقودة قبل الإزالة: {missing_before}")
    print(f"Missing values before removal: {missing_before}")
    
    df_clean = df_clean.dropna()
    
    missing_after = df_clean.isnull().sum().sum()
    print(f"\nالقيم المفقودة بعد الإزالة: {missing_after}")
    print(f"Missing values after removal: {missing_after}")
    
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
    
    # حساب توزيع الفئات
    class_distribution = df['Class_att'].value_counts()
    print(f"\nتوزيع الفئات:")
    print("Class distribution:")
    print(class_distribution)
    
    # الإحصائيات الوصفية للأعمدة الرقمية
    print(f"\nالإحصائيات الوصفية:")
    print("Descriptive statistics:")
    numeric_columns = df.select_dtypes(include=[np.number]).columns
    print(df[numeric_columns].describe())
    
    return class_distribution  # إرجاع النتائج


def create_visualizations(df, class_distribution):
    """
    دالة لإنشاء الرسوم البيانية
    Function to create visualizations
    """
    print("\n" + "=" * 50)
    print("إنشاء الرسوم البيانية")
    print("=" * 50)
    
    # إنشاء figure كبيرة
    fig = plt.figure(figsize=(16, 12))
    
    # الرسم البياني 1: توزيع الفئات
    ax1 = plt.subplot(2, 3, 1)
    colors = ['#FF6B6B', '#4ECDC4']
    bars = ax1.bar(class_distribution.index, class_distribution.values, color=colors)
    ax1.set_xlabel('Class (الفئة)', fontsize=11)
    ax1.set_ylabel('Count (العدد)', fontsize=11)
    ax1.set_title('Class Distribution\nتوزيع الفئات', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # إضافة القيم على الأعمدة
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}', ha='center', va='bottom', fontsize=10)
    
    # الرسم البياني 2: مخطط دائري للفئات
    ax2 = plt.subplot(2, 3, 2)
    ax2.pie(class_distribution.values, labels=class_distribution.index, 
           autopct='%1.1f%%', startangle=90, colors=colors)
    ax2.set_title('Percentage Distribution\nالنسبة المئوية', fontsize=12, fontweight='bold')
    
    # الرسم البياني 3: توزيع القيم في الأعمدة الرقمية
    ax3 = plt.subplot(2, 3, 3)
    numeric_columns = df.select_dtypes(include=[np.number]).columns[:6]
    
    # حساب متوسطات الأعمدة الرقمية
    means = df[numeric_columns].mean()
    ax3.barh(range(len(means)), means.values, color='#45B7D1')
    ax3.set_yticks(range(len(means)))
    ax3.set_yticklabels(means.index, fontsize=9)
    ax3.set_xlabel('Mean Value (المتوسط)', fontsize=11)
    ax3.set_title('Average Feature Values\nمتوسط قيم الميزات', fontsize=12, fontweight='bold')
    ax3.grid(axis='x', alpha=0.3)
    
    # الرسم البياني 4: مصفوفة الارتباط (correlation matrix)
    ax4 = plt.subplot(2, 3, 4)
    numeric_data = df.select_dtypes(include=[np.number]).iloc[:, :6]
    correlation = numeric_data.corr()
    
    im = ax4.imshow(correlation, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
    ax4.set_xticks(range(len(correlation.columns)))
    ax4.set_yticks(range(len(correlation.columns)))
    ax4.set_xticklabels(correlation.columns, rotation=45, ha='right', fontsize=8)
    ax4.set_yticklabels(correlation.columns, fontsize=8)
    ax4.set_title('Correlation Matrix\nمصفوفة الارتباط', fontsize=12, fontweight='bold')
    plt.colorbar(im, ax=ax4)
    
    # الرسم البياني 5: Box plot لأول 5 أعمدة
    ax5 = plt.subplot(2, 3, 5)
    df.boxplot(column=numeric_columns.tolist(), ax=ax5)
    ax5.set_xticklabels(numeric_columns, rotation=45, ha='right', fontsize=8)
    ax5.set_ylabel('Value (القيمة)', fontsize=11)
    ax5.set_title('Feature Distribution (Box Plot)\nتوزيع الميزات', fontsize=12, fontweight='bold')
    ax5.grid(alpha=0.3)
    
    # الرسم البياني 6: إحصائيات عامة
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    
    # حساب الإحصائيات
    total_samples = len(df)
    normal_samples = class_distribution.get('Normal', 0)
    abnormal_samples = class_distribution.get('Abnormal', 0)
    num_features = len(df.columns) - 1
    
    # نص الإحصائيات
    stats_text = f"""
    إحصائيات البيانات (Data Statistics):
    
    إجمالي العينات: {total_samples}
    Total Samples: {total_samples}
    
    عينات طبيعية: {normal_samples}
    Normal Samples: {normal_samples}
    
    عينات غير طبيعية: {abnormal_samples}
    Abnormal Samples: {abnormal_samples}
    
    عدد الميزات: {num_features}
    Number of Features: {num_features}
    
    نسبة التوازن: {(min(normal_samples, abnormal_samples) / max(normal_samples, abnormal_samples) * 100):.1f}%
    Balance Ratio: {(min(normal_samples, abnormal_samples) / max(normal_samples, abnormal_samples) * 100):.1f}%
    """
    
    ax6.text(0.1, 0.5, stats_text, fontsize=11, 
            verticalalignment='center', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))
    
    plt.suptitle('Lower Back Pain Dataset Analysis\nتحليل بيانات آلام أسفل الظهر', 
                fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # حفظ الرسم في مجلد البيانات النظيفة
    output_dir = 'clean_data/lower_back_pain'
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
    output_dir = 'clean_data/lower_back_pain'
    os.makedirs(output_dir, exist_ok=True)  # إنشاء المجلد إذا لم يكن موجوداً
    
    # حفظ البيانات النظيفة
    output_path = os.path.join(output_dir, 'cleaned.csv')
    df.to_csv(output_path, index=False)
    print(f"\nتم حفظ البيانات في: {output_path}")
    
    # حفظ الإحصائيات
    stats = df.describe()
    stats_path = os.path.join(output_dir, 'statistics.csv')
    stats.to_csv(stats_path)
    print(f"تم حفظ الإحصائيات في: {stats_path}")


def main():
    """
    الدالة الرئيسية
    Main function
    """
    print("بدء معالجة بيانات آلام أسفل الظهر")
    print("Starting Lower Back Pain Data Preprocessing")
    print("=" * 50)
    
    # تحميل البيانات
    df = load_data()
    
    # تنظيف البيانات
    df_clean = clean_data(df)
    
    # تحليل البيانات
    class_distribution = analyze_data(df_clean)
    
    # إنشاء الرسوم البيانية
    create_visualizations(df_clean, class_distribution)
    
    # حفظ البيانات المعالجة
    save_processed_data(df_clean)
    
    print("\n" + "=" * 50)
    print("اكتملت المعالجة المسبقة بنجاح!")
    print("Preprocessing completed successfully!")
    print("=" * 50)


# تشغيل البرنامج
if __name__ == "__main__":
    main()

