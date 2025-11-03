"""
ملف معالجة بيانات التهاب مفصل الركبة
Preprocessing script for Knee Osteoarthritis Dataset
"""

import os  # استيراد مكتبة نظام التشغيل للتعامل مع الملفات
import pandas as pd  # استيراد pandas لمعالجة البيانات
import numpy as np  # استيراد numpy للحسابات الرياضية
from PIL import Image  # استيراد PIL لمعالجة الصور
import matplotlib.pyplot as plt  # استيراد matplotlib للرسوم البيانية
import seaborn as sns  # استيراد seaborn للرسوم البيانية المتقدمة

# تعيين اللغة العربية للرسوم البيانية
plt.rcParams['font.family'] = 'DejaVu Sans'  # تعيين خط يدعم العربية

def load_data_info():
    """
    دالة لتحميل معلومات البيانات من المجلدات
    Function to load data information from folders
    """
    # مسار مجلد البيانات
    data_path = 'data/knee_osteoarthritis'
    
    # قوائم لحفظ المعلومات
    folders = ['train', 'test', 'val']  # قائمة المجلدات
    class_counts = {}  # قاموس لحفظ عدد الصور في كل فئة
    total_images = 0  # متغير لحفظ العدد الإجمالي للصور
    
    print("=" * 50)  # طباعة خط فاصل
    print("تحميل معلومات بيانات التهاب مفصل الركبة")  # طباعة العنوان
    print("=" * 50)
    
    # التكرار على كل مجلد
    for folder in folders:
        folder_path = os.path.join(data_path, folder)  # بناء مسار المجلد
        if os.path.exists(folder_path):  # التحقق من وجود المجلد
            print(f"\nمجلد: {folder}")  # طباعة اسم المجلد
            
            # التكرار على المجلدات الفرعية (الفئات 0-4)
            for class_folder in os.listdir(folder_path):
                class_path = os.path.join(folder_path, class_folder)  # مسار فئة معينة
                
                if os.path.isdir(class_path):  # التحقق إذا كان مجلد
                    # حساب عدد الصور في هذه الفئة
                    image_count = len([f for f in os.listdir(class_path) if f.endswith('.png')])
                    
                    # حفظ المعلومات
                    key = f"{folder}_class_{class_folder}"
                    class_counts[key] = image_count
                    total_images += image_count
                    
                    print(f"  الفئة {class_folder}: {image_count} صورة")  # طباعة عدد الصور
    
    return class_counts, total_images  # إرجاع المعلومات


def analyze_image_properties():
    """
    دالة لتحليل خصائص الصور
    Function to analyze image properties
    """
    data_path = 'data/knee_osteoarthritis/train'  # مسار مجلد التدريب
    image_properties = []  # قائمة لحفظ خصائص الصور
    
    print("\n" + "=" * 50)
    print("تحليل خصائص الصور")
    print("=" * 50)
    
    # التكرار على الفئات
    for class_folder in ['0', '1', '2', '3', '4']:
        class_path = os.path.join(data_path, class_folder)  # مسار فئة معينة
        
        if os.path.exists(class_path):  # التحقق من وجود المجلد
            # أخذ أول 10 صور كعينة
            images = [f for f in os.listdir(class_path) if f.endswith('.png')][:10]
            
            # التكرار على الصور
            for img_name in images:
                img_path = os.path.join(class_path, img_name)  # مسار الصورة
                
                try:
                    img = Image.open(img_path)  # فتح الصورة
                    
                    # حفظ خصائص الصورة
                    image_properties.append({
                        'class': class_folder,
                        'width': img.width,  # عرض الصورة
                        'height': img.height,  # ارتفاع الصورة
                        'mode': img.mode  # نمط الصورة (RGB, L, إلخ)
                    })
                except Exception as e:
                    print(f"خطأ في تحميل الصورة {img_name}: {e}")
    
    # تحويل إلى DataFrame
    df_props = pd.DataFrame(image_properties)
    
    return df_props  # إرجاع البيانات


def create_visualizations(class_counts, df_props):
    """
    دالة لإنشاء الرسوم البيانية
    Function to create visualizations
    """
    print("\n" + "=" * 50)
    print("إنشاء الرسوم البيانية")
    print("=" * 50)
    
    # إنشاء figure بثلاثة subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))  # إنشاء شبكة 2x2
    fig.suptitle('Knee Osteoarthritis Dataset Analysis', fontsize=16, fontweight='bold')
    
    # الرسم البياني 1: توزيع الفئات في البيانات التدريبية
    train_counts = {}  # قاموس لحفظ عدد الصور في التدريب
    for key, value in class_counts.items():
        if 'train' in key:  # إذا كان من بيانات التدريب
            class_num = key.split('_')[-1]  # استخراج رقم الفئة
            train_counts[class_num] = value
    
    if train_counts:
        ax1 = axes[0, 0]  # تحديد موقع الرسم الأول
        classes = sorted(train_counts.keys())  # ترتيب الفئات
        counts = [train_counts[c] for c in classes]  # استخراج الأعداد
        
        # رسم مخطط أعمدة
        bars = ax1.bar(classes, counts, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])
        ax1.set_xlabel('KL Grade (الفئة)', fontsize=12)  # تسمية المحور X
        ax1.set_ylabel('Number of Images (عدد الصور)', fontsize=12)  # تسمية المحور Y
        ax1.set_title('Distribution of KL Grades in Training Data', fontsize=13, fontweight='bold')
        ax1.grid(axis='y', alpha=0.3)  # إضافة شبكة
        
        # إضافة القيم على الأعمدة
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontsize=10)
    
    # الرسم البياني 2: مقارنة بين التدريب والاختبار
    if df_props is not None and not df_props.empty:
        ax2 = axes[0, 1]  # تحديد موقع الرسم الثاني
        
        # رسم توزيع أبعاد الصور
        ax2.scatter(df_props['width'], df_props['height'], 
                   c=pd.to_numeric(df_props['class']), 
                   cmap='viridis', alpha=0.6)
        ax2.set_xlabel('Width (العرض)', fontsize=12)
        ax2.set_ylabel('Height (الارتفاع)', fontsize=12)
        ax2.set_title('Image Dimensions Distribution', fontsize=13, fontweight='bold')
        ax2.grid(alpha=0.3)
    
    # الرسم البياني 3: إحصائيات الفئات
    if train_counts:
        ax3 = axes[1, 0]  # تحديد موقع الرسم الثالث
        
        # رسم مخطط دائري
        ax3.pie(counts, labels=[f'Grade {c}' for c in classes], 
               autopct='%1.1f%%', startangle=90,
               colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])
        ax3.set_title('Percentage Distribution of KL Grades', fontsize=13, fontweight='bold')
    
    # الرسم البياني 4: ملخص الإحصائيات
    ax4 = axes[1, 1]  # تحديد موقع الرسم الرابع
    ax4.axis('off')  # إخفاء المحاور
    
    # حساب الإحصائيات
    total_train = sum([v for k, v in class_counts.items() if 'train' in k])
    total_test = sum([v for k, v in class_counts.items() if 'test' in k])
    total_val = sum([v for k, v in class_counts.items() if 'val' in k])
    
    # نص الإحصائيات
    stats_text = f"""
    إحصائيات البيانات (Data Statistics):
    
    إجمالي صور التدريب: {total_train:,}
    Total Training Images: {total_train:,}
    
    إجمالي صور الاختبار: {total_test:,}
    Total Test Images: {total_test:,}
    
    إجمالي صور التحقق: {total_val:,}
    Total Validation Images: {total_val:,}
    
    إجمالي الصور: {total_train + total_test + total_val:,}
    Total Images: {total_train + total_test + total_val:,}
    
    عدد الفئات: 5 (0-4)
    Number of Classes: 5 (0-4)
    """
    
    ax4.text(0.1, 0.5, stats_text, fontsize=11, 
            verticalalignment='center', family='monospace')
    
    plt.tight_layout()  # ضبط التخطيط
    
    # حفظ الرسم في مجلد البيانات النظيفة
    output_dir = 'clean_data/knee_osteoarthritis'
    os.makedirs(output_dir, exist_ok=True)  # التأكد من وجود المجلد
    output_path = os.path.join(output_dir, 'analysis.png')
    
    plt.savefig(output_path, dpi=300, bbox_inches='tight')  # حفظ الرسم
    print(f"\nتم حفظ الرسم البياني في: {output_path}")
    plt.show()  # عرض الرسم


def save_summary(class_counts, total_images):
    """
    دالة لحفظ ملخص البيانات في ملف CSV
    Function to save data summary to CSV file
    """
    # إنشاء مجلد البيانات النظيفة
    output_dir = 'clean_data/knee_osteoarthritis'
    os.makedirs(output_dir, exist_ok=True)  # إنشاء المجلد إذا لم يكن موجوداً
    
    # تحويل البيانات إلى DataFrame
    summary_data = []
    
    for key, value in class_counts.items():
        parts = key.split('_')
        summary_data.append({
            'Dataset': parts[0],  # اسم مجموعة البيانات
            'Class': parts[-1],  # رقم الفئة
            'Count': value  # العدد
        })
    
    df_summary = pd.DataFrame(summary_data)
    
    # حفظ الملف في المجلد الجديد
    output_path = os.path.join(output_dir, 'summary.csv')
    df_summary.to_csv(output_path, index=False)  # حفظ الملف
    
    print(f"\nتم حفظ الملخص في: {output_path}")


def main():
    """
    الدالة الرئيسية
    Main function
    """
    print("بدء معالجة بيانات التهاب مفصل الركبة")
    print("Starting Knee Osteoarthritis Data Preprocessing")
    print("=" * 50)
    
    # تحميل معلومات البيانات
    class_counts, total_images = load_data_info()
    
    # تحليل خصائص الصور
    df_props = analyze_image_properties()
    
    # إنشاء الرسوم البيانية
    create_visualizations(class_counts, df_props)
    
    # حفظ الملخص
    save_summary(class_counts, total_images)
    
    print("\n" + "=" * 50)
    print("اكتملت المعالجة المسبقة بنجاح!")
    print("Preprocessing completed successfully!")
    print("=" * 50)


# تشغيل البرنامج
if __name__ == "__main__":
    main()

