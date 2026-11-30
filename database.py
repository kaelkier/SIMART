import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
PRODUCT_FILE=BASE_DIR/"product.json"
TRANSAKSI_PRODUCT=BASE_DIR/"tansaksi.json"
def load_data(file_path):
    '''membaca file json jika file tidak ada,atau kosong kembalikan list'''
    if not file_path.exists():
        save_data(file_path,[])
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data,list) else[]
    except (json.JSONDecodeError,OSError):
        print('peringatan : ',file_path.name,'kosong')
        return []