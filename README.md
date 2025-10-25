# YOLOv11 Gemi Tespiti Projesi

Bu proje, "boat" (gemi) tespiti yapmak için eğitilmiş bir YOLO modelidir. 

Eğitim Google Colab üzerinde 100 epoch sürmüş ve model, doğrulama setinde **%63.9 mAP50** skoruna ulaşmıştır.

## Kurulum

Bu projeyi çalıştırmak için:

1.  Bir sanal ortam oluşturun (`python -m venv env`).
2.  Sanal ortamı aktif edin (`env\Scripts\activate`).
3.  Gerekli kütüphaneleri kurun:
    ```
    pip install -r requirements.txt
    ```

## Kullanım (Tahmin)

İndirilen `best.pt` modelini kullanarak yeni bir resim üzerinde tahmin yapmak için: