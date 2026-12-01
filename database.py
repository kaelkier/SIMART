import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
PRODUCT_FILE=BASE_DIR/"product.json"
TRANSAKSI_PRODUCT=BASE_DIR/"transaksi.json"

def load_data(file_path):
    '''membaca file json jika file tidak ada,atau kosong kembalikan list'''
    
    try:
        if not file_path.exists():
                save_data(file_path,[])
                return[]
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data,list) else[]
    except (json.JSONDecodeError,OSError):
        print('peringatan : ',file_path.name,'kosong')
        return []
    
def save_data(file_path, data):
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4,ensure_ascii=False)


def get_product():
    return load_data(PRODUCT_FILE)

def save_product(product):
    save_data(PRODUCT_FILE,product)

def transaksi_get():
    return load_data(TRANSAKSI_PRODUCT)

def transaksi_save(transaksi):
    save_data(TRANSAKSI_PRODUCT,transaksi)
