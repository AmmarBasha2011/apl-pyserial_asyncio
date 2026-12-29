Last updated: 2026-12-04

# مكتبة pyserial_asyncio للغة APL

مكتبة serial_asyncio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serial_asyncio`.

## التثبيت

```
عمار مكتبة تحميل pyserial_asyncio
```

أو من داخل مشروعك:

```apl
استورد serial_asyncio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `serial_asyncio`، فلازم تكون متسطبة:

```
pip install pyserial-asyncio
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيريال_اسينسيو_إنشاء_سيريال_كونيكتيون` | `serial_asyncio.create_serial_connection` | دالة |
| `سيريال_اسينسيو_افتح_سيريال_كونيكتيون` | `serial_asyncio.open_serial_connection` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت` | `serial_asyncio.SerialTransport` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_أغلق` | `serial_asyncio.SerialTransport.close` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ابورت` | `serial_asyncio.SerialTransport.abort` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_اكتب` | `serial_asyncio.SerialTransport.write` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_اكتب_يوف` | `serial_asyncio.SerialTransport.write_eof` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_باوس_ريدينج` | `serial_asyncio.SerialTransport.pause_reading` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_جلب_اكتب_بوفير_حجم` | `serial_asyncio.SerialTransport.get_write_buffer_size` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_جلب_يكسترا_معلومات` | `serial_asyncio.SerialTransport.get_extra_info` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ريسوم_ريدينج` | `serial_asyncio.SerialTransport.resume_reading` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ضبط_اكتب_بوفير_ليميتس` | `serial_asyncio.SerialTransport.set_write_buffer_limits` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_فلوش` | `serial_asyncio.SerialTransport.flush` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_كان_اكتب_يوف` | `serial_asyncio.SerialTransport.can_write_eof` | دالة |
| `سيريال_اسينسيو_سيريال_ترانسبورت_هل_كلوسينج` | `serial_asyncio.SerialTransport.is_closing` | دالة |
| `سيريال_اسينسيو_كونيكتيون_فور_سيريال` | `serial_asyncio.connection_for_serial` | دالة |
