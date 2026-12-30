# أتمتة تقارير التطوع (CSV / Excel / pandas)

تطبيق مهام الأسبوع (27–31 ديسمبر 2026) ضمن مسار البرمجة الخلفية وقواعد البيانات في **جمعية عقول للتنمية المهنية**.

## الملفات المنجزة
- **`requirements.txt`** *(الأربعاء)*: الحزم المطلوبة لتشغيل المشروع.
- **`excel_csv_io.py`** *(الأحد)*: إنشاء ملف Excel تجريبي وتصديره إلى CSV باستخدام `openpyxl` و`csv`.
- **`analyze_volunteers.py`** *(الاثنين)*: تحليل أعداد وساعات المتطوعين حسب المدينة باستخدام `pandas`.
- **`report_generator.py`** *(الثلاثاء والخميس)*: توليد تقرير شهري تلقائي (`monthly_report.md`) من ملف Excel أو CSV.

## البيئة الافتراضية والتشغيل
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python excel_csv_io.py
python analyze_volunteers.py
python report_generator.py
