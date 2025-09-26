#!/usr/bin/env python3
"""
Call Center VAPI.ai Test Script
Bu script n8n workflow'ünüzü manuel olarak test etmenizi sağlar.
"""

import requests
import json
import time
from datetime import datetime

class VAPICallCenter:
    def __init__(self, api_key, assistant_id, phone_number_id):
        self.api_key = api_key
        self.assistant_id = assistant_id
        self.phone_number_id = phone_number_id
        self.base_url = "https://api.vapi.ai"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def start_call(self, customer_data):
        """
        VAPI.ai ile telefon araması başlatır
        """
        url = f"{self.base_url}/call"
        
        payload = {
            "assistantId": self.assistant_id,
            "assistantOverrides": {
                "variableValues": {
                    "fullName": customer_data.get("full_name", ""),
                    "email": customer_data.get("email", ""),
                    "date": datetime.now().isoformat(),
                    "phoneNumber": customer_data.get("phone", ""),
                    "agentInformation": customer_data.get("agent_info", "")
                }
            },
            "phoneNumberId": self.phone_number_id,
            "customer": {
                "number": customer_data.get("phone", "")
            }
        }
        
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Arama başlatma hatası: {e}")
            return None
    
    def check_call_status(self, call_id):
        """
        Arama durumunu kontrol eder
        """
        url = f"{self.base_url}/call/{call_id}"
        
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Durum kontrol hatası: {e}")
            return None
    
    def monitor_call(self, call_id, max_wait_time=300):
        """
        Arama tamamlanana kadar takip eder
        """
        print(f"Arama takip ediliyor (ID: {call_id})")
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            status = self.check_call_status(call_id)
            
            if status:
                current_status = status.get("status", "unknown")
                print(f"Arama durumu: {current_status}")
                
                if current_status == "ended":
                    print("Arama tamamlandı!")
                    return status
                
            time.sleep(10)  # 10 saniye bekle
        
        print("Maksimum bekleme süresi aşıldı.")
        return None

def main():
    print("=== VAPI.ai Call Center Test ===")
    print()
    
    # Yapılandırma - BURAYA KENDİ BİLGİLERİNİZİ GİRİN
    api_key = input("VAPI.ai API Key'inizi girin: ").strip()
    if not api_key:
        api_key = "(insert api)"  # Varsayılan placeholder
    
    assistant_id = input("Assistant ID'nizi girin: ").strip()
    if not assistant_id:
        assistant_id = "(insert)"  # Varsayılan placeholder
    
    phone_number_id = input("Phone Number ID'nizi girin: ").strip()
    if not phone_number_id:
        phone_number_id = "(insert)"  # Varsayılan placeholder
    
    print()
    
    # Müşteri bilgileri
    customer_data = {
        "full_name": input("Müşteri adı soyadı: ").strip() or "Test Kullanıcı",
        "email": input("Müşteri email: ").strip() or "test@example.com",
        "phone": input("Müşteri telefon numarası (+90...): ").strip() or "+905551234567",
        "agent_info": input("AI Agent açıklaması: ").strip() or "Test amaçlı arama"
    }
    
    print("\n=== Arama Başlatılıyor ===")
    print(f"Müşteri: {customer_data['full_name']}")
    print(f"Telefon: {customer_data['phone']}")
    print(f"Email: {customer_data['email']}")
    print()
    
    # Call Center başlat
    call_center = VAPICallCenter(api_key, assistant_id, phone_number_id)
    
    # Aramayı başlat
    result = call_center.start_call(customer_data)
    
    if result:
        call_id = result.get("id")
        print(f"Arama başlatıldı! Call ID: {call_id}")
        print(f"Arama detayları: {json.dumps(result, indent=2)}")
        
        # Arama durumunu takip et
        if call_id:
            monitor = input("\nArama durumunu takip etmek istiyor musunuz? (y/n): ").lower()
            if monitor == 'y':
                final_status = call_center.monitor_call(call_id)
                if final_status:
                    print("\n=== Final Arama Raporu ===")
                    print(json.dumps(final_status, indent=2))
    else:
        print("Arama başlatılamadı!")
        print("\nKontrol edilecek noktalar:")
        print("1. API Key doğru mu?")
        print("2. Assistant ID doğru mu?")
        print("3. Phone Number ID doğru mu?")
        print("4. İnternet bağlantınız var mı?")
        print("5. VAPI.ai hesabınızda yeterli kredi var mı?")

if __name__ == "__main__":
    main()