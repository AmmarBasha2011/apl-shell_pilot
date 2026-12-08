# مكتبة shell_pilot للغة APL

مكتبة shell_pilot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `shell_pilot`.

## التثبيت

```
عمار مكتبة تحميل shell_pilot
```

أو من داخل مشروعك:

```apl
استورد shell_pilot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `shell_pilot`، فلازم تكون متسطبة:

```
pip install shell-pilot
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شيل_بيلوت_اسينك_تدفق` | `shell_pilot.AsyncStream` | دالة |
| `شيل_بيلوت_اسينك_تدفق_أغلق` | `shell_pilot.AsyncStream.close` | دالة |
| `شيل_بيلوت_اسينك_تدفق_اقرأ_كل` | `shell_pilot.AsyncStream.read_all` | دالة |
| `شيل_بيلوت_اسينك_تدفق_تكرار_أسطر` | `shell_pilot.AsyncStream.iter_lines` | دالة |
| `شيل_بيلوت_اسينك_تدفق_تكرار_بايتات` | `shell_pilot.AsyncStream.iter_bytes` | دالة |
| `شيل_بيلوت_اسينك_تدفق_تيرمينات` | `shell_pilot.AsyncStream.terminate` | دالة |
| `شيل_بيلوت_اسينك_تدفق_كيل` | `shell_pilot.AsyncStream.kill` | دالة |
| `شيل_بيلوت_تدفق` | `shell_pilot.Stream` | دالة |
| `شيل_بيلوت_تدفق_أغلق` | `shell_pilot.Stream.close` | دالة |
| `شيل_بيلوت_تدفق_اقرأ_كل` | `shell_pilot.Stream.read_all` | دالة |
| `شيل_بيلوت_تدفق_تكرار_أسطر` | `shell_pilot.Stream.iter_lines` | دالة |
| `شيل_بيلوت_تدفق_تكرار_بايتات` | `shell_pilot.Stream.iter_bytes` | دالة |
| `شيل_بيلوت_تدفق_تيرمينات` | `shell_pilot.Stream.terminate` | دالة |
| `شيل_بيلوت_تدفق_كيل` | `shell_pilot.Stream.kill` | دالة |
| `شيل_بيلوت_شغّل` | `shell_pilot.run` | دالة |
| `شيل_بيلوت_شغّل_اسينك` | `shell_pilot.run_async` | دالة |
| `شيل_بيلوت_كمد` | `shell_pilot.Cmd` | دالة |
| `شيل_بيلوت_كمد_تدفق` | `shell_pilot.Cmd.stream` | دالة |
| `شيل_بيلوت_كمد_تدفق_اسينك` | `shell_pilot.Cmd.stream_async` | دالة |
| `شيل_بيلوت_كمد_شغّل` | `shell_pilot.Cmd.run` | دالة |
| `شيل_بيلوت_كمد_شغّل_اسينك` | `shell_pilot.Cmd.run_async` | دالة |
| `شيل_بيلوت_كمد_ويث_ستدين` | `shell_pilot.Cmd.with_stdin` | دالة |
| `شيل_بيلوت_كمد_ويث_كود` | `shell_pilot.Cmd.with_cwd` | دالة |
| `شيل_بيلوت_كمد_ويث_ينف` | `shell_pilot.Cmd.with_env` | دالة |
| `شيل_بيلوت_كوماند_خطأ` | `shell_pilot.CommandError` | دالة |
| `شيل_بيلوت_مهلة_منتهي` | `shell_pilot.TimeoutExpired` | دالة |
| `شيل_بيلوت_نتيجة` | `shell_pilot.Result` | دالة |
| `شيل_بيلوت_نتيجة_ريس_عند_خطأ` | `shell_pilot.Result.raise_on_error` | دالة |
