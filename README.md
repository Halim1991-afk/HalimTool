# 🔥 Halimtool - ماسح المنافذ التعليمي

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**للأغراض التعليمية والتدريبية فقط.** استخدام هذه الأداة على أجهزة دون إذن صريح يعتبر جريمة إلكترونية يعاقب عليها القانون. أنا غير مسؤول عن أي استخدام غير قانوني.

## ✨ الميزات
- **مسح متعدد الخيوط** لتسريع الفحص.
- **اكتشاف الخدمات** المعروفة (SSH, HTTP, MySQL, ...).
- **تحديد نطاق مخصص** للمنافذ عبر `-p`.
- **التحكم بعدد الخيوط** `-t` لتوازن بين السرعة واستهلاك المعالج.
- **فحص Ping مسبق** لتجنب المسح على أجهزة ميتة.
- **حفظ تقرير** بنتائج المسح تلقائياً بصيغة نصية.

## 🚀 طريقة الاستخدام

```bash
git clone https://github.com/اسم_المستخدم/halimtool.git
cd halimtool
python halimtool.py -h
# مسح المنافذ الافتراضية (1-1024) على موقع اختبار
python halimtool.py scanme.nmap.org

# مسح منافذ محددة (20 إلى 80)
python halimtool.py 192.168.1.1 -p 20-80

# مسح منفذ واحد بسرعة فائقة (300 خيط)
python halimtool.py scanme.nmap.org -p 443 -t 300

# تجاوز فحص Ping
python halimtool.py 8.8.8.8 --skip-ping

---

### الخطوة 4: إنشاء ترخيص MIT (مهم للحماية القانونية)
```bash
nano LICENSE
MIT License

Copyright (c) 2026 [HalimAzizi]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
