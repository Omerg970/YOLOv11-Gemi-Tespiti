import xml.etree.ElementTree as ET
import os
import glob

# Bu, gemi_tespiti.yaml dosyanızdaki sınıf ismiyle aynı SIRADA olmalıdır!
CLASSES = ['gemi'] 

def convert_annotation(image_id, xml_path, output_path):
    """Tek bir XML dosyasını okur ve YOLO formatında TXT dosyası yazar."""
    
    # XML dosyasının tam yolunu oluştur
    xml_file = os.path.join(xml_path, f'{image_id}.xml')
    if not os.path.exists(xml_file):
        print(f"UYARI: {xml_file} bulunamadı. Atlanıyor.")
        return

    try:
        tree = ET.parse(xml_file)
    except ET.ParseError:
        print(f"HATA: {xml_file} dosyası bozuk veya okunamıyor. Atlanıyor.")
        return
        
    root = tree.getroot()
    size = root.find('size')
    
    # Resim boyutlarını al
    w = int(size.find('width').text)
    h = int(size.find('height').text)

    # YOLO etiket dosyasını oluştur ve aç
    out_file = open(os.path.join(output_path, f'{image_id}.txt'), 'w')

    for obj in root.iter('object'):
        difficult_element = obj.find('difficult')
        difficult = difficult_element.text if difficult_element is not None else '0'
        
        cls = obj.find('name').text
        if cls not in CLASSES or int(difficult) == 1:
            continue
        
        # Sınıf indeksini al (Bizde sadece 0)
        cls_id = CLASSES.index(cls)
        
        # XML formatındaki köşe koordinatlarını al
        xmlbox = obj.find('bndbox')
        xmin = int(xmlbox.find('xmin').text)
        ymin = int(xmlbox.find('ymin').text)
        xmax = int(xmlbox.find('xmax').text)
        ymax = int(xmlbox.find('ymax').text)
        
        # YOLO formatına dönüştür (Merkez x, merkez y, genişlik, yükseklik)
        dw = 1./w
        dh = 1./h
        x = (xmin + xmax) / 2.0
        y = (ymin + ymax) / 2.0
        w_box = xmax - xmin
        h_box = ymax - ymin
        
        # Normalize et ve yuvarla
        x = round(x * dw, 6)
        y = round(y * dh, 6)
        w_box = round(w_box * dw, 6)
        h_box = round(h_box * dh, 6)
        
        # TXT dosyasına yaz
        out_file.write(f"{cls_id} {x} {y} {w_box} {h_box}\n")

    out_file.close()

# Ana Fonksiyon
def process_data_split(split_name):
    print(f"\n--- {split_name.upper()} Veri Seti İşleniyor ---")
    
    # Klasör yolları
    data_root = 'datasets/gemi_veri'
    xml_dir = os.path.join(data_root, 'annotations', split_name)
    output_dir = os.path.join(data_root, 'labels', split_name)
    
    # Çıktı klasörünün varlığını kontrol et/oluştur
    os.makedirs(output_dir, exist_ok=True)
    
    # XML dosyalarını bul ve işleyeceğimiz için uzantısını belirtelim
    xml_list = glob.glob(os.path.join(xml_dir, '*.xml'))
    
    # XML dosya adlarından image_id'yi çıkar
    image_ids = [os.path.splitext(os.path.basename(xml))[0] for xml in xml_list]

    for image_id in image_ids:
        convert_annotation(image_id, xml_dir, output_dir)
    
    print(f"Başarıyla {len(image_ids)} etiket dosyası işlendi.")


if __name__ == '__main__':
    # İşleme başlamadan önce labels klasörlerini oluştur (split_data'dan bağımsız çalışabilir)
    os.makedirs('datasets/gemi_veri/labels/train', exist_ok=True)
    os.makedirs('datasets/gemi_veri/labels/val', exist_ok=True)
    
    # 'train' ve 'val' veri setlerini işler
    process_data_split('train')
    process_data_split('val')
    print("\n[TAMAMLANDI] Tüm XML etiketleri YOLO formatına dönüştürüldü!")