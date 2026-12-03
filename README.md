# Glitserin optik xossalari (Python + Flask)

Sindirish ko'rsatkichi n ning to'lqin uzunligi va haroratga bog'liqligini hisoblaydi, grafik chizadi,
tajriba natijalarini nazariya bilan solishtiradi, CSV va PDF hisobot beradi.

## Nimalar bor
- Hisoblash: to'lqin uzunligi va haroratdan n; tez tanlash tugmalari (405, 532, 589.3, 632.8 nm va h.k.)
- Ikki grafik: n(T) va n(lambda)
- Nazariy jadval: tanlangan to'lqin uzunligi uchun haroratlar oralig'ida, CSV bilan
- Tajriba natijalari: o'lchangan n ni nazariya bilan solishtirish, farq va RMSE
- Hisobot: mavzu, ism, sana, izoh bilan PDF (brauzerda "Hisobot" tugmasi -> PDF sifatida saqlash)
- Diapazondan tashqari nuqtalar `*` bilan belgilanadi

## Ishga tushirish (Windows)
1. Python o'rnating: https://www.python.org/downloads/ . O'rnatishda pastdagi **"Add python.exe to PATH"** ni belgilang.
2. VS Code'da shu papkani oching (File -> Open Folder), Terminal -> New Terminal.
3. Ketma-ket yozing:
   ```
   pip install -r requirements.txt
   python app.py
   ```
4. Brauzerda oching: http://127.0.0.1:5000

`python` topilmasa, `py app.py` va `py -m pip install -r requirements.txt` ni sinab ko'ring.

PyCharm'da: papkani File -> Open bilan oching, "No module named 'flask'" chiqsa **Install Package** ni bosing
(yoki PyCharm terminalida `pip install flask`), keyin `app.py` ni Run qiling.

## Fayllar
- `optika.py` - formulalar va koeffitsientlar (manba izohda)
- `app.py` - Flask server (`/api/calc`, `/api/curve`)
- `templates/index.html` - sayt sahifasi
- `static/chart.umd.js` - grafik kutubxonasi (internetsiz ishlaydi)

## Ilmiy asos
Model: "Chromatic dispersion and thermal coefficients of hygroscopic liquids: 5 glycols and glycerol",
Scientific Data (2023), 2024-yildagi tuzatilgan koeffitsientlar bilan.
https://pmc.ncbi.nlm.nih.gov/articles/PMC10719242/
Aniq diapazon: 394-1071 nm, 1-45 C. Undan tashqarisi ekstrapolyatsiya (sahifada ogohlantirish chiqadi).
Hisobotga yozishdan oldin manbani o'zingiz ham tekshiring.
