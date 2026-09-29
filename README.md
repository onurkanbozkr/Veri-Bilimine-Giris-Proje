# Müşteri Segmentasyonu için K-Means Kümeleme Analizi

Bu proje, **Veri Bilimine Giriş** dersi kapsamında gerçekleştirilmiştir. Projede, müşterilerin **yıllık gelir** ve **harcama skoru** değişkenleri kullanılarak K-Means kümeleme algoritması ile müşteri segmentasyonu gerçekleştirilmiştir.

Çalışmanın temel amacı, benzer gelir ve harcama davranışlarına sahip müşterileri belirleyerek veri odaklı müşteri analizi ve segmentasyon yaklaşımını uygulamaktır.

## Proje Kapsamı

Proje kapsamında aşağıdaki çalışmalar gerçekleştirilmiştir:

* Veri setinin incelenmesi ve hazırlanması
* Veri ön işleme ve veri kalitesinin kontrol edilmesi
* Eksik değer ve aykırı gözlem kontrolleri
* Değişkenlerin incelenmesi ve modelleme için uygun değişkenlerin seçilmesi
* Keşifsel veri analizi (EDA)
* Verilerin görselleştirilmesi
* Elbow yöntemi ile uygun küme sayısının belirlenmesi
* K-Means kümeleme algoritmasının uygulanması
* Oluşturulan müşteri segmentlerinin analiz edilmesi ve yorumlanması

## Veri Seti

Çalışmada, **Mall Customer Segmentation Data** veri seti kullanılmıştır.

Veri setinde müşterilere ilişkin aşağıdaki değişkenler bulunmaktadır:

* Customer ID
* Gender
* Age
* Annual Income
* Spending Score

Kümeleme modelinde müşterilerin **Annual Income** ve **Spending Score** değişkenleri kullanılmıştır.

## Kullanılan Yöntem

### K-Means Kümeleme

K-Means algoritması kullanılarak müşteriler, yıllık gelir ve harcama skorları arasındaki benzerliklere göre gruplandırılmıştır.

Küme sayısının belirlenmesinde **Elbow (Dirsek) Yöntemi** kullanılmış ve analiz sonucunda **5 kümenin** uygun olduğu belirlenmiştir.

Oluşturulan kümeler genel olarak şu müşteri profillerini temsil etmektedir:

1. Düşük gelir – düşük harcama
2. Düşük gelir – yüksek harcama
3. Orta gelir – orta harcama
4. Yüksek gelir – düşük harcama
5. Yüksek gelir – yüksek harcama

## Kullanılan Teknolojiler

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Scikit-learn**
* **Jupyter Notebook**

## Proje Dosyaları

| Dosya                                | Açıklama                                          |
| ------------------------------------ | ------------------------------------------------- |
| `musteri_segmentasyonu_kmeans.ipynb` | Jupyter Notebook üzerinde gerçekleştirilen analiz |
| `musteri_segmentasyonu_kmeans.py`    | Python kaynak kodu                                |
| `Mall_Customers.csv`                 | Kullanılan veri seti                              |
| `Nihai Rapor.docx`                   | Proje raporu                                      |
| `requirements.txt`                   | Kullanılan Python kütüphaneleri                   |

## Proje Çıktıları

Analiz sonucunda müşteriler gelir ve harcama davranışlarına göre **5 farklı segmente** ayrılmıştır.

Kümeleme sonuçları, farklı müşteri gruplarının davranışlarının karşılaştırılması ve veri odaklı müşteri analizi açısından değerlendirilmiştir.

## Çalıştırma

Projeyi çalıştırmak için gerekli Python kütüphaneleri `requirements.txt` dosyasında yer almaktadır.

Python dosyasını çalıştırmak için:

```bash
pip install -r requirements.txt
python musteri_segmentasyonu_kmeans.py
```

Alternatif olarak:

```text
musteri_segmentasyonu_kmeans.ipynb
```

dosyası Jupyter Notebook veya Google Colab ortamında çalıştırılabilir.

## Grup Üyeleri

* **Onurkan Bozkır**
* **Egehan Akar**
* **Mert Çelenligil**

## Proje Amacı

Bu çalışma ile veri setinin hazırlanmasından analiz edilmesine, görselleştirilmesinden kümeleme modelinin oluşturulmasına kadar temel bir **veri analizi ve makine öğrenmesi iş akışı** uygulanmıştır.
