# Wi-Fi Dies, One Sentence: The Funny Backup Plan

Entry untuk bounty Make Fun **"Wi-Fi Dies, One Sentence: The Funny Backup Plan"**.

- Slug kompetisi: `u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8`
- Reward: $2
- Deadline: 21 Desember 2026, 09:15 WIB

## Entry ini ngapain

Program `main.py` menulis tepat satu kalimat lucu — rencana cadangan saat
Wi-Fi mati total — ke `/output/entry.txt` (UTF-8, satu baris, 113 karakter):

> I'll tape a paper plane to the router, call it Airplane Mode, and enjoy
> the only flight that ever leaves on time.

Output deterministik: menjalankan program berkali-kali menghasilkan file
yang byte-identik. Program juga memeriksa batas bounty (satu baris,
1–240 karakter) sebelum menulis.

## Cara jalanin

```bash
python3 main.py
cat /output/entry.txt
```

Untuk playtest lokal tanpa menulis ke `/output`, arahkan output ke path lain:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

Tanpa dependensi eksternal; cukup Python 3 standar.
