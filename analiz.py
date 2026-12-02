import pandas as pd
import sqlite3
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

# 1.ADIM: VERİYİ ÇEKME

url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
df = pd.read_csv(url)
print(df.dtypes) # TotalCharges: str olarak girilmiş yani (" ") bu şekilde gözüktüğü için tüm sütunu str olarak girmiş.

# 1.1. Veri Temizleme: Boşlukları NaN yapıp 0 ile dolduruyoruz.
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0) 

# 1.2. Veritabanına Aktarım (SQL)

baglanti = sqlite3.connect(":memory:")
df.to_sql("musteriler", baglanti, index=False)

# 1.3. İş Sorusu (SQL): Hangi sözleşme türünde müşteri kaybı daha yüksek?
sorgu = """
SELECT
    Contract AS sozlesme_turu,
    Count(*) AS musteri_sayisi,
    ROUND(AVG(MonthlyCharges), 2) AS ort_aylik_fatura,
    ROUND(AVG(CASE WHEN Churn = 'Yes' THEN 100.0 ELSE 0.0 END), 1) AS kayip_yuzdesi
FROM musteriler
GROUP BY Contract
ORDER BY kayip_yuzdesi DESC
"""
ozet = pd.read_sql_query(sorgu, baglanti)
print(ozet)

# 2.ADIM: İSTATİSTİKSEL KANIT VE GİTHUB GRAFİĞİ
# 2.1. Ki-Kare Testi: Sözleşme türü ile kayıp arasındaki ilişki anlamlı mı?
capraz_tablo = pd.crosstab(df["Contract"], df["Churn"])
chi2, p_chi2, _, _ = stats.chi2_contingency(capraz_tablo)
print(f"\nKi-Kare p-değeri: {p_chi2:.4f}")

# 2.2. t-Testi: Ayrılanların aylık faturası kalanlardan yüksek mi?
ayrilan = df[df["Churn"] == "Yes"]["MonthlyCharges"]
kalan = df[df["Churn"] == "No"]["MonthlyCharges"]
t_skor, p_ttest = stats.ttest_ind(ayrilan, kalan)
print(f"t-Testi p-değeri: {p_ttest:.4f}")
print(f"Ayrılan Ort. Fatura: {ayrilan.mean():.2f}$ | Kalan Ort. Fatura: {kalan.mean():.2f}$")

# 2.3. GitHub İçin Grafik Oluşturma
plt.figure(figsize=(8, 5))
sns.barplot(data=ozet, x="sozlesme_turu", y="kayip_yuzdesi", hue="sozlesme_turu", palette="Reds_r", legend=False)
plt.title("Sözleşme Türüne Göre Müşteri Kayıp Oranı (%)")
plt.xlabel("Sözleşme Türü")
plt.ylabel("Kayıp Yüzdesi (%)")
plt.tight_layout()
plt.savefig("kayip_grafigi.png")
print("\nGrafik klasöre kaydedildi!")