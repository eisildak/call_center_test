# Call Center VAPI.ai Workflow

Bu proje VAPI.ai servisiyle entegre bir call center otomasyonu içerir.

## Dosyalar

- `call center umutcakirai.json` - n8n workflow dosyası
- `call_center_test.py` - Test scripti

## Kurulum ve Çalıştırma

### Yöntem 1: Python Test Scripti (Önerilen - Hızlı Test)

1. **Python kurulumu kontrol edin:**
   ```
   python --version
   ```

2. **Requests kütüphanesini kurun:**
   ```
   pip install requests
   ```

3. **Test scriptini çalıştırın:**
   ```
   python call_center_test.py
   ```

### Yöntem 2: n8n ile Tam Workflow

1. **Node.js 20+ kurun** (zaten kurulu)

2. **n8n'i Docker ile çalıştırın:**
   ```
   docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
   ```

3. **Tarayıcıda açın:**
   http://localhost:5678

4. **Workflow'ü import edin:**
   - n8n arayüzünde "Import from file" seçin
   - `call center umutcakirai.json` dosyasını seçin

## Gerekli Ayarlar

Bu workflow'ü çalıştırmadan önce şu bilgileri edinmeniz gerekir:

### VAPI.ai Hesabı

1. https://vapi.ai adresinde hesap oluşturun
2. API Key alın
3. Bir Assistant oluşturun (Assistant ID)
4. Bir telefon numarası satın alın (Phone Number ID)

### Zorunlu Değişiklikler

JSON dosyasındaki şu değerleri değiştirin:

- `"Bearer (insert api)"` → `"Bearer YOUR_ACTUAL_API_KEY"`
- `"assistantId": "(insert)"` → `"assistantId": "YOUR_ASSISTANT_ID"`
- `"phoneNumberId": "(insert)"` → `"phoneNumberId": "YOUR_PHONE_NUMBER_ID"`

## Workflow Nasıl Çalışır?

1. **Form Verisi Alır:** Müşteri bilgileri (ad, email, telefon)
2. **VAPI.ai'a İstek Gönderir:** AI asistan ile arama başlatır
3. **Arama Durumunu Takip Eder:** Arama bitene kadar kontrol eder
4. **Sonuç Döner:** Arama sonucu ve detayları

## Kullanım Senaryoları

- **Satış Aramaları:** Potansiyel müşterilere otomatik arama
- **Randevu Hatırlatması:** Müşterilere randevu hatırlatma
- **Müşteri Hizmetleri:** 7/24 otomatik destek
- **Anket ve Feedback:** Müşteri memnuniyeti araştırması

## Sorun Giderme

### n8n başlamıyor?
- Node.js versiyonunu kontrol edin (20+ olmalı)
- Docker Desktop çalışıyor mu kontrol edin

### API çalışmıyor?
- VAPI.ai API key'iniz doğru mu?
- Assistant ID ve Phone Number ID doğru mu?
- Hesabınızda yeterli kredi var mı?

### Arama başlamıyor?
- Telefon numarası formatı doğru mu? (+90XXXXXXXXXX)
- VAPI.ai hesabınız aktif mi?

## İletişim

Sorularınız için:
- VAPI.ai dokümantasyonu: https://docs.vapi.ai
- n8n dokümantasyonu: https://docs.n8n.io

## Lisans

Bu proje eğitim amaçlıdır. Ticari kullanım için VAPI.ai lisans şartlarını kontrol edin.