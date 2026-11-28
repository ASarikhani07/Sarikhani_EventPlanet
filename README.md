# EventPlanet

EventPlanet یک پروژه برای مدیریت و برنامه‌ریزی رویدادهاست که با Django و Django REST Framework توسعه داده شده است.

در این پروژه دو نوع کاربر وجود دارد: شرکت‌کننده و برگزارکننده. برگزارکنندگان می‌توانند رویدادهای خود را ایجاد و مدیریت کنند، برای آن‌ها مرحله تعریف کنند و نتایج را منتشر کنند. شرکت‌کنندگان نیز می‌توانند در رویدادها ثبت‌نام کنند و پس از پایان آن‌ها بازخورد ثبت کنند.

برای مدیریت ویژگی‌های متغیر رویدادها از روش EAV استفاده شده است. اطلاعات پروژه در PostgreSQL ذخیره می‌شوند و اجرای آن با Docker انجام می‌شود.

## اجرا

ابتدا یک فایل `.env` در مسیر اصلی پروژه بسازید و مقادیر زیر را در آن قرار دهید:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=eventplanet
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=db
DB_PORT=5432
```

سپس برای اجرای پروژه دستور زیر را وارد کنید:

```bash
docker compose up --build
```

برای ساخت کاربر مدیر:

```bash
docker compose exec web python manage.py createsuperuser
```
