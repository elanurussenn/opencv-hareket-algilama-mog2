# OpenCV MOG2 ile Hareket Algılama

Bu proje, Python ve OpenCV kullanılarak canlı kamera görüntüsünde hareketli nesneleri algılamak için hazırlanmıştır. Projede MOG2 arka plan çıkarma yöntemi kullanılarak hareket eden alanlar tespit edilir ve bu alanların etrafına dikdörtgen çizilir.

## Proje Amacı

Bu projenin amacı, kameradan alınan görüntüde arka plan ile hareketli nesneleri ayırarak basit bir hareket algılama sistemi oluşturmaktır. Hareket eden bölgeler maske üzerinde beyaz olarak gösterilir ve ana görüntüde yeşil kutu ile işaretlenir.

## Kullanılan Teknolojiler

* Python
* OpenCV
* MOG2 Background Subtraction
* Contour Detection
* Morphological Operations

## Özellikler

* Canlı kamera görüntüsü alma
* MOG2 yöntemiyle hareketli nesne algılama
* Siyah-beyaz hareket maskesi oluşturma
* Küçük gürültüleri temizleme
* Hareketli nesnelerin etrafına kutu çizme
* `q` tuşu ile uygulamadan çıkış

## Kurulum

Projeyi bilgisayarınıza indirin:

```bash
git clone https://github.com/kullanici-adiniz/opencv-hareket-algilama-mog2.git
```

Proje klasörüne girin:

```bash
cd opencv-hareket-algilama-mog2
```

Gerekli kütüphaneyi yükleyin:

```bash
pip install -r requirements.txt
```

## Kullanım

Projeyi çalıştırmak için:

```bash
python hareket_algilama_mog2.py
```

Program çalıştığında bilgisayar kamerası açılır. Hareket eden nesneler ekranda yeşil dikdörtgen ile gösterilir.

Çıkmak için klavyeden `q` tuşuna basabilirsiniz.

## Dosya Yapısı

```txt
opencv-hareket-algilama-mog2/
│
├── hareket_algilama_mog2.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Çalışma Mantığı

Program kameradan görüntü alır ve her kareyi MOG2 arka plan çıkarma yöntemiyle analiz eder. Arka plandan farklı olan hareketli bölgeler maske üzerinde beyaz olarak görünür. Daha sonra bu bölgelerin konturları bulunur ve belirli bir büyüklüğün üzerindeki hareketli alanların etrafına dikdörtgen çizilir.

## Geliştirilebilir Özellikler

* Hareket algılandığında alarm eklenebilir.
* Hareket algılandığında görüntü kaydı yapılabilir.
* Nesne sayısı ekranda gösterilebilir.
* Kamera yerine video dosyası kullanılabilir.

## Lisans

Bu proje eğitim ve geliştirme amacıyla hazırlanmıştır.
