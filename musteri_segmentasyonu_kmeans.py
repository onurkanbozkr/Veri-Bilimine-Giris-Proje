# -*- coding: utf-8 -*-
"""
END 377 Veri Bilimine Giriş
Proje: Müşteri Segmentasyonu için K-Means Kümeleme Analizi

Bu dosya, Mall Customer Segmentation veri seti üzerinde:
1) Veri setini okuma
2) Eksik veri kontrolü
3) Tanımlayıcı istatistikler
4) Dağılım grafiği
5) Elbow yöntemi
6) K-Means kümeleme modeli
7) Segmentlerin görselleştirilmesi
adımlarını gerçekleştirir.

Gerekli dosya:
- Mall_Customers.csv
Bu CSV dosyasını bu .py dosyasıyla aynı klasöre koyunuz.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans


def load_dataset():
    """Veri setini aynı klasörden veya Colab Drive yolundan okumayı dener."""
    possible_paths = [
        "Mall_Customers.csv",
        "/content/drive/MyDrive/Colab Notebooks/Mall_Customers.csv"
    ]

    for path in possible_paths:
        if os.path.exists(path):
            print(f"Veri seti okundu: {path}")
            return pd.read_csv(path)

    raise FileNotFoundError(
        "Mall_Customers.csv bulunamadı. Dosyayı kod dosyasıyla aynı klasöre koyunuz."
    )


def main():
    # 1. Veri setinin yüklenmesi
    df = load_dataset()

    # 2. Veri setinin genel kontrolü
    print("\nİlk 5 gözlem:")
    print(df.head())

    print("\nVeri seti boyutu:")
    print(df.shape)

    print("\nEksik veri kontrolü:")
    print(df.isnull().sum())

    # 3. Tanımlayıcı istatistikler
    numeric_columns = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]
    print("\nTanımlayıcı istatistikler:")
    print(df[numeric_columns].describe())

    # 4. Modelde kullanılacak değişkenlerin seçilmesi
    X = df[["Annual Income (k$)", "Spending Score (1-100)"]]

    # 5. Müşteri dağılım grafiği
    plt.figure(figsize=(8, 6))
    plt.scatter(df["Annual Income (k$)"], df["Spending Score (1-100)"])
    plt.title("Customer Distribution")
    plt.xlabel("Annual Income (k$)")
    plt.ylabel("Spending Score (1-100)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("sekil_1_musteri_dagilimi.png", dpi=300)
    plt.show()

    # 6. Elbow yöntemi ile uygun küme sayısının belirlenmesi
    wcss = []

    for i in range(1, 11):
        kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
        kmeans.fit(X)
        wcss.append(kmeans.inertia_)

    plt.figure(figsize=(8, 6))
    plt.plot(range(1, 11), wcss, marker="o")
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters")
    plt.ylabel("WCSS")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("sekil_2_elbow_yontemi.png", dpi=300)
    plt.show()

    # 7. K-Means modelinin uygulanması
    kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(X)

    print("\nKüme dağılımları:")
    print(df["Cluster"].value_counts().sort_index())

    print("\nKümelere göre ortalama değerler:")
    print(df.groupby("Cluster")[["Age", "Annual Income (k$)", "Spending Score (1-100)"]].mean())

    # 8. K-Means segment grafiği
    plt.figure(figsize=(8, 6))
    plt.scatter(
        X["Annual Income (k$)"],
        X["Spending Score (1-100)"],
        c=df["Cluster"],
        cmap="viridis"
    )

    # Küme merkezlerini grafikte göstermek
    centers = kmeans.cluster_centers_
    plt.scatter(
        centers[:, 0],
        centers[:, 1],
        marker="X",
        s=200,
        edgecolor="black",
        label="Cluster Centers"
    )

    plt.title("Customer Segments")
    plt.xlabel("Annual Income (k$)")
    plt.ylabel("Spending Score (1-100)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("sekil_3_kmeans_segmentleri.png", dpi=300)
    plt.show()

    # 9. Küme bilgisi eklenmiş veri setini dışa aktarma
    df.to_csv("Mall_Customers_with_Clusters.csv", index=False)
    print("\nKüme bilgisi eklenmiş veri seti kaydedildi: Mall_Customers_with_Clusters.csv")


if __name__ == "__main__":
    main()
