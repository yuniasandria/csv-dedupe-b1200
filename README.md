# Fastest CSV Dedupe Sprint in Node

main.py menulis program Node (main.mjs) yang membaca CSV dari argv[2] dan menulis hasil dedupe ke argv[3] atau file .out.
Satu pass: header dipertahankan sekali, baris data duplikat persis dibuang dengan satu Set probe per baris (trik size), urutan asli terjaga, CRLF dinormalkan, dan output digabung sekali di akhir.
