"""
ملف تشغيل جميع المعالجات المسبقة
Script to run all preprocessing files
"""

import os  # استيراد مكتبة نظام التشغيل
import sys  # استيراد مكتبة النظام
import subprocess  # استيراد مكتبة تشغيل الأوامر

def print_header(text):
    """
    دالة لطباعة عنوان مميز
    Function to print a styled header
    """
    print("\n" + "=" * 60)  # طباعة خط فاصل
    print(text.center(60))  # طباعة النص في المنتصف
    print("=" * 60 + "\n")  # طباعة خط فاصل


def run_preprocessing_script(script_name):
    """
    دالة لتشغيل ملف معالجة مسبقة
    Function to run a preprocessing script
    """
    print_header(f"تشغيل: {script_name}")  # طباعة العنوان
    
    try:
        # تشغيل الملف باستخدام Python
        result = subprocess.run(
            [sys.executable, script_name],  # الأمر: python script_name
            capture_output=False,  # عدم التقاط المخرجات (اعرضها مباشرة)
            check=True  # رفع خطأ إذا فشل التشغيل
        )
        
        print(f"✅ اكتمل بنجاح: {script_name}\n")  # رسالة نجاح
        return True  # إرجاع نجاح
        
    except subprocess.CalledProcessError as e:
        # في حالة حدوث خطأ
        print(f"❌ خطأ في تشغيل: {script_name}")
        print(f"Error: {e}\n")
        return False  # إرجاع فشل
    
    except FileNotFoundError:
        # في حالة عدم وجود الملف
        print(f"❌ الملف غير موجود: {script_name}\n")
        return False


def main():
    """
    الدالة الرئيسية
    Main function
    """
    print_header("🦴 نظام تشخيص أمراض الجهاز العضلي الهيكلي")
    print_header("بدء تشغيل جميع المعالجات المسبقة")
    
    # قائمة ملفات المعالجة المسبقة
    preprocessing_scripts = [
        ("preprocess_knee_osteoarthritis.py", "معالجة بيانات التهاب مفصل الركبة"),
        ("preprocess_disease_symptoms.py", "معالجة بيانات الأمراض والأعراض"),
        ("preprocess_lower_back_pain.py", "معالجة بيانات آلام أسفل الظهر"),
        ("preprocess_lumbar_spine_mri.py", "معالجة بيانات الرنين المغناطيسي")
    ]
    
    # متغيرات للإحصائيات
    successful = 0  # عدد الملفات الناجحة
    failed = 0  # عدد الملفات الفاشلة
    
    print("سيتم تشغيل {} ملف معالجة مسبقة...\n".format(len(preprocessing_scripts)))
    
    # التكرار على كل ملف
    for script_file, description in preprocessing_scripts:
        print(f"📊 {description}")  # طباعة الوصف
        
        # التحقق من وجود الملف
        if os.path.exists(script_file):
            # تشغيل الملف
            if run_preprocessing_script(script_file):
                successful += 1  # زيادة عدد الناجحة
            else:
                failed += 1  # زيادة عدد الفاشلة
        else:
            print(f"⚠️  تحذير: الملف {script_file} غير موجود!\n")
            failed += 1
    
    # طباعة الملخص النهائي
    print_header("ملخص التشغيل")
    print(f"✅ نجح: {successful} ملف")
    print(f"❌ فشل: {failed} ملف")
    print(f"📊 الإجمالي: {len(preprocessing_scripts)} ملف\n")
    
    # طباعة الملفات الناتجة المتوقعة
    print_header("الملفات الناتجة")
    print("📁 مجلد البيانات النظيفة: clean_data/")
    print()
    print("📊 knee_osteoarthritis/")
    print("   - summary.csv")
    print("   - analysis.png")
    print()
    print("📊 disease_and_symptoms/")
    print("   - cleaned.csv")
    print("   - unique_symptoms.csv (131 عرض)")
    print("   - unique_diseases.csv (41 مرض)")
    print("   - analysis.png")
    print()
    print("📊 lower_back_pain/")
    print("   - cleaned.csv")
    print("   - statistics.csv")
    print("   - analysis.png")
    print()
    print("📊 lumbar_spine_mri/")
    print("   - cleaned.csv")
    print("   - conditions_list.csv")
    print("   - analysis.png")
    print()
    print("📁 إجمالي: 12 ملف في 4 مجلدات منظمة")
    print()
    
    if failed == 0:
        print_header("🎉 اكتملت جميع المعالجات بنجاح!")
    else:
        print_header("⚠️  بعض المعالجات فشلت، يرجى التحقق من الأخطاء")
    
    return successful, failed


# تشغيل البرنامج
if __name__ == "__main__":
    try:
        successful, failed = main()  # تشغيل الدالة الرئيسية
        
        # إنهاء البرنامج بالحالة المناسبة
        if failed > 0:
            sys.exit(1)  # إنهاء مع خطأ
        else:
            sys.exit(0)  # إنهاء بنجاح
            
    except KeyboardInterrupt:
        # في حالة إيقاف البرنامج يدوياً
        print("\n\n⚠️  تم إيقاف البرنامج من قبل المستخدم")
        sys.exit(1)
    
    except Exception as e:
        # في حالة حدوث خطأ غير متوقع
        print(f"\n\n❌ خطأ غير متوقع: {e}")
        sys.exit(1)

