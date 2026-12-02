# Telekom Müşteri Kaybı (Churn) Analizi

## Proje Amacı
7.043 müşterilik telekom verisi üzerinde müşteri kaybını (churn) tetikleyen temel faktörleri **SQL** ve **istatistiksel hipotez testleri** ile tespit etmek.

## Kullanılan Araçlar
* **Python:** Pandas, SciPy, Matplotlib, Seaborn
* **Veritabanı:** SQLite3 (SQL sorgulama, `CASE WHEN`, `GROUP BY`)

## Temel Bulgular
* **Sözleşme Etkisi:** Aylık (*Month-to-month*) sözleşmeli müşterilerin **%42,7'si** aboneliği iptal ederken, 1 yıllık sözleşmelerde bu oran **%11,3**, 2 yıllık sözleşmelerde ise **%2,8** seviyesindedir *(Ki-Kare Testi $p < 0.001$)*.
* **Fatura Tutarı Etkisi:** Ayrılan müşterilerin ortalama aylık faturası (**74,44$**), kalan müşterilerden (**61,27$**) istatistiksel olarak anlamlı derecede yüksektir *(Bağımsız Örneklem t-Testi $p < 0.001$)*.

![Sözleşme Türüne Göre Müşteri Kayıp Oranı](kayip_grafigi.png)