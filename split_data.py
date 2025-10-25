import os
import random
import shutil

# --- AYARLAR ---
# Veri seti ana yolu (Bu yolda images ve annotations klasörlerinin olması beklenir)
DATA_DIR = 'datasets/gemi_veri'

# Doğrulama (val) için ayrılacak oran ( %10 )
VAL_RATIO = 0.10 
# -----------------

def split_files(file_list, val_ratio):
    random.shuffle(file_list) # Dosya listesini karıştır (Rastgelelik burada sağlanır)
    val_size = int(len(file_list) * val_ratio)
    
    val_files = file_list[:val_size]
    train_files = file_list[val_size:]
    
    return train_files, val_files

def move_files(files, source_dir, dest_dir):
    os.makedirs(dest_dir, exist_ok=True)
    for f in files:
        src_path = os.path.join(source_dir, f)
        dest_path = os.path.join(dest_dir, f)
        # Dosyayı taşı
        shutil.move(src_path, dest_path)

if __name__ == '__main__':
    # --- İmajları İşleme ---
    print("Resimler (images) için dosyalar listeleniyor...")
    
    # Tüm resimlerin bulunduğu ana klasör
    source_img_dir = os.path.join(DATA_DIR, 'images')
    
    # Sadece resim dosyalarını (.jpg, .png) listele
    img_files = [f for f in os.listdir(source_img_dir) 
                 if f.endswith(('.jpg', '.png', '.jpeg'))]
    
    # Dosyaları rastgele train ve val olarak ayır
    train_imgs, val_imgs = split_files(img_files, VAL_RATIO)
    
    # Resimlerin taşınacağı hedef klasörleri
    dest_img_train = os.path.join(source_img_dir, 'train')
    dest_img_val = os.path.join(source_img_dir, 'val')
    
    # Dosyaları taşı
    move_files(train_imgs, source_img_dir, dest_img_train)
    move_files(val_imgs, source_img_dir, dest_img_val)

    print(f"Resimler başarıyla ayrıldı: Train: {len(train_imgs)}, Val: {len(val_imgs)}")
    
    # --- XML Etiketlerini İşleme ---
    print("\nXML etiketleri (annotations) taşınıyor...")
    
    # XML'lerin bulunduğu ana klasör
    source_xml_dir = os.path.join(DATA_DIR, 'annotations')
    
    # Resim dosyası adlarına karşılık gelen XML dosya adlarını oluştur
    train_xmls = [os.path.splitext(f)[0] + '.xml' for f in train_imgs]
    val_xmls = [os.path.splitext(f)[0] + '.xml' for f in val_imgs]
    
    # XML'lerin taşınacağı hedef klasörler
    dest_xml_train = os.path.join(source_xml_dir, 'train')
    dest_xml_val = os.path.join(source_xml_dir, 'val')

    # Dosyaları taşı
    move_files(train_xmls, source_xml_dir, dest_xml_train)
    move_files(val_xmls, source_xml_dir, dest_xml_val)
    
    print(f"XML etiketleri başarıyla ayrıldı. Kontrol: Train: {len(train_xmls)}, Val: {len(val_xmls)}")
    print("\n[TAMAMLANDI] Dosyalarınız tamamen rastgele ayrılmıştır.")