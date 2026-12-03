# Saytni internetga qo'yish (Render, bepul)

Natija: `https://glitserin-sayt.onrender.com` kabi manzil, hamma brauzerdan ochadi. HTTPS avtomatik.
Bepul rejada sayt 15 daqiqa hech kim kirmasa "uxlaydi"; keyingi kirishda 30-60 soniya ochiladi, keyin tez ishlaydi.

## 1. GitHub'ga yuklash
1. github.com -> **+ -> New repository** -> nomi `glitserin-sayt` -> **Public** yoki Private -> Create.
2. **uploading an existing file** -> shu papkadagi hamma narsani yuklang:
   `app.py`, `optika.py`, `requirements.txt`, `render.yaml`, `README.md`, `.gitignore`
   va **papkalarning o'zini**: `templates` va `static`.
   (Papkalarni papka holida sudrang. Yuklangach repo sahifasida `templates` va `static` papka bo'lib ko'rinsin,
   ichidagi fayllar asosiy ro'yxatda alohida turmasin.)
3. **Commit changes**.

## 2. Render'da ishga tushirish
1. render.com -> **Get Started** -> **GitHub bilan kirish** (Sign up with GitHub).
2. **New + -> Web Service** -> `glitserin-sayt` repo'sini tanlang (GitHub'ga ruxsat so'rasa, shu repoga bering).
3. Sozlamalar (render.yaml bor, ko'pchiligi o'zi to'ladi). Agar qo'lda to'ldirsangiz:
   - Language: **Python 3**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4`
   - Instance Type: **Free**
4. **Create Web Service**. 3-5 daqiqada "Live" bo'ladi, tepada manzil chiqadi.

Kod o'zgarsa: GitHub'ga yangi faylni yuklang (Commit), Render o'zi qayta yig'adi.

## Xavfsizlik
- Saytda parol, kalit, baza yo'q. Tajriba natijalari faqat har bir foydalanuvchining brauzerida saqlanadi.
- Server faqat hisoblaydi; kiritilgan qiymatlar tekshiriladi.
- Xavfsizlik sarlavhalari (CSP va boshqalar) qo'shilgan.
