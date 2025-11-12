# main.py

import pandas as pd
import numpy as np

def clean_student_data(input_file):
    """Öğrenci verilerini temizler ve analiz için hazırlar."""
    
    print("="*80)
    print("VERİ TEMİZLEME SÜRECİ BAŞLIYOR")
    print("="*80 + "\n")
    
    # Veriyi oku
    print(f"📂 Veri okunuyor: {input_file}\n")
    df = pd.read_csv(input_file)
    
    print("📊 ORİJİNAL VERİ:")
    print(df)
    print(f"\nBoyut: {df.shape}")
    print("\n" + "="*80 + "\n")
    
    # 1. DUPLICATE HANDLING
    print("🔍 ADIM 1: Tekrar Eden Satırları Çıkarma")
    print("-" * 80)
    duplicates_count = df.duplicated().sum()
    print(f"Tekrar eden satır sayısı: {duplicates_count}")
    
    if duplicates_count > 0:
        print("\nTekrar eden satırlar:")
        duplicate_rows = df[df.duplicated(keep=False)]
        print(duplicate_rows)
        df = df.drop_duplicates()
        print(f"✅ {duplicates_count} tekrar eden satır çıkarıldı.")
    
    print(f"Yeni boyut: {df.shape}")
    print("\n" + "="*80 + "\n")
    
    # 2. STANDARDIZATION
    print("🔤 ADIM 2: 'Major' Sütununu Standartlaştırma")
    print("-" * 80)
    print("Önceki değerler:", df['Major'].tolist())
    
    df['Major'] = df['Major'].str.lower().str.strip()
    
    print("Sonraki değerler:", df['Major'].tolist())
    print("✅ Major sütunu küçük harfe çevrildi ve boşluklar temizlendi.")
    print("\n" + "="*80 + "\n")
    
    # 3. MISSING DATA IMPUTATION
    print("🔧 ADIM 3: Eksik Verileri Doldurma (Median ile)")
    print("-" * 80)
    missing_count = df['Course_Grade'].isna().sum()
    print(f"Course_Grade'de eksik değer sayısı: {missing_count}")
    
    if missing_count > 0:
        print(f"\nEksik değerler:")
        print(df[df['Course_Grade'].isna()][['Name', 'Course_Grade']])
        
        median_grade = df['Course_Grade'].median()
        print(f"\nMevcut değerlerin Medianı: {median_grade}")
        
        df['Course_Grade'] = df['Course_Grade'].fillna(median_grade)
        print(f"✅ Eksik değerler {median_grade} ile dolduruldu.")
    
    print("\nGüncel Course_Grade değerleri:")
    print(df[['Name', 'Course_Grade']])
    print("\n" + "="*80 + "\n")
    
    # 4. CASTING
    print("📅 ADIM 4: 'Date_Enrolled' Sütununu Datetime'a Çevirme")
    print("-" * 80)
    print(f"Önceki veri tipi: {df['Date_Enrolled'].dtype}")
    print(f"Örnek değerler: {df['Date_Enrolled'].head(3).tolist()}")
    
    df['Date_Enrolled'] = pd.to_datetime(df['Date_Enrolled'], format='mixed')
    
    print(f"\nSonraki veri tipi: {df['Date_Enrolled'].dtype}")
    print(f"Örnek değerler: {df['Date_Enrolled'].head(3).tolist()}")
    print("✅ Date_Enrolled datetime tipine dönüştürüldü.")
    print("\n" + "="*80 + "\n")
    
    # 5. FINAL CHECK
    print("📊 ADIM 5: Final Kontrol - Ortalama Hesaplama")
    print("-" * 80)
    final_mean = df['Course_Grade'].mean()
    print(f"✨ Temizlenmiş Course_Grade ORTALAMASI: {final_mean:.2f}")
    
    print("\n📈 Course_Grade İstatistikleri:")
    print(df['Course_Grade'].describe())
    print("\n" + "="*80 + "\n")
    
    # TEMİZLENMİŞ VERİ
    print("✨ TEMİZLENMİŞ VERİ:")
    print(df)
    
    print("\n📋 Veri Tipleri:")
    print(df.dtypes)
    
    # Temizlenmiş veriyi kaydet
    output_file = 'data/students_cleaned.csv'
    df.to_csv(output_file, index=False)
    print(f"\n💾 Temizlenmiş veri kaydedildi: {output_file}")
    
    print("\n" + "="*80)
    print("✅ VERİ TEMİZLEME SÜRECİ TAMAMLANDI!")
    print("="*80)
    
    return df, final_mean


if __name__ == "__main__":
    # Ana fonksiyonu çalıştır
    cleaned_df, mean_grade = clean_student_data('data/students.csv')
    
    print(f"\n🎯 FINAL SONUÇ:")
    print(f"Course_Grade Ortalaması = {mean_grade:.2f}")