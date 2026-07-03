from utils.extract import scrape_main
from utils.transform import clean_data
from utils.load import load_to_csv

def run_etl():
    """
    Fungsi pusat untuk menjalankan seluruh alur ETL Fashion Studio.
    """
    print("=== SISTEM ETL FASHION STUDIO DIMULAI ===")
    
    try:
        # 1. TAHAP EXTRACT
        data_mentah = scrape_main()
        
        # 2. TAHAP TRANSFORM
        data_bersih = clean_data(data_mentah)        
        # 3. TAHAP LOAD
        sukses = load_to_csv(data_bersih, "products.csv")
        
        if sukses:
            print("=== PROSES ETL SELESAI DENGAN SUKSES ===")
        else:
            print("=== PROSES ETL SELESAI, TAPI GAGAL MENYIMPAN CSV ===")            
    except Exception as e:
        print(f"=== PROSES ETL GAGAL DI TENGAH JALAN KARENA: {e} ===")

if __name__ == "__main__":
    run_etl()