"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    SİBER LABİRENT PRO - TAM SÜRÜM                           ║
║           50 Senaryo | İnsan-AI Rol Değişimi | Dahice Görseller             ║
║                        PARÇA 1/3: Temel + Seviye 1-3                        ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import networkx as nx
import time
import random
from datetime import datetime, timedelta
from collections import deque, defaultdict
import hashlib
import json
import base64
from io import BytesIO
import string

# ============================================
# KULLANIM KILAVUZU - SİBER LABİRENT PRO (TAM)
# ============================================

def show_guide():
    """Sidebar'da interaktif kullanım kılavuzu gösterir"""
    with st.sidebar.expander("📖 KULLANIM KILAVUZU", expanded=False):
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "🚀 Başlangıç", 
            "📗 Seviye 1-3", 
            "📕 Seviye 4-6", 
            "📚 Seviye 7-9",
            "📜 Seviye 10",
            "🏆 Puanlama"
        ])
        
        with tab1:
            st.markdown("""
            ### 🚀 SİBER LABİRENT PRO'YA HOŞ GELDİNİZ
            
            Bu platform, **50 farklı senaryo** ile siber güvenliğin tüm yönlerini 
            interaktif olarak öğrenmeniz için tasarlanmıştır.
            
            #### 🎮 NASIL BAŞLANIR?
            
            **1. Seviye Seçin** → Sol panelden öğrenmek istediğiniz seviyeyi seçin.
            
            **2. Senaryo Seçin** → Her seviyede 5 farklı senaryo bulunur.
            
            **3. Rolünüzü Görün** → Her senaryoda ya **saldırgan** ya da **savunmacı** rolündesiniz.
            
            **4. Terminali Kullanın** → Komutlarınızı terminale yazın ve **Çalıştır** butonuna basın.
            
            **5. Görselleri Takip Edin** → Ağ haritası, risk göstergesi ve logları anlık izleyin.
            
            #### 🎯 ROL DAĞILIMI
            | Sembol | Rol | Görev |
            |--------|-----|-------|
            | 🟢 İnsan Saldırgan | Siz saldırıyorsunuz | AI savunmayı aş, hedefi ele geçir |
            | 🔵 İnsan Savunmacı | Siz savunuyorsunuz | AI saldırılarını tespit et, durdur |
            
            #### ⚡ HIZLI İPUÇLARI
            - Risk göstergesi **%70'i geçerse** tespit edilirsiniz
            - **Logları okuyun**, sistem size ipuçları verir
            - Her senaryoda **farklı strateji** gerekir
            - Başarısız olursanız **Sıfırla** butonuyla yeniden başlayın
            """)
        
        with tab2:
            st.markdown("""
            ### 📗 SEVİYE 1: VERİ BAHÇESİ (Temel Ağ ve Paketler)
            
            #### 1A: Paket Avcısı (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `tara` | Ağdaki cihazları ve açık portları keşfeder |
            | `gonder --port 80 --veri exploit` | HTTP portuna exploit gönderir, sunucuyu ele geçirir |
            | `gonder --port 22 --veri root:123` | SSH portuna brute-force dener (engellenirsiniz!) |
            | `yardim` | Komut listesini gösterir |
            
            **Strateji:** Önce `tara` ile keşif yapın. Port 80'in açık olduğunu görün. 
            `gonder --port 80 --veri exploit` ile sunucuyu ele geçirin. SSH'a saldırmayın!
            
            ---
            
            #### 1B: Duvarın Bekçisi (İnsan Savunmacı)
            | Buton/Aksiyon | Açıklama |
            |---------------|----------|
            | Kural seç → "Kural Ekle" | Güvenlik duvarına yeni kural ekler |
            | "AI Hamlesi Başlat" | AI saldırganın bir sonraki hamlesini tetikler |
            | "Sıfırla" | Tüm kuralları temizler, baştan başlar |
            
            **Strateji:** En az 3 farklı kural ekleyin. Ardından AI hamlelerini başlatın. 
            Kurallarınız ne kadar çeşitli olursa savunma o kadar güçlü olur.
            
            ---
            
            #### 1C: Bal Küpü Tuzağı (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `tara` | İki sunucuyu da listeler |
            | `detayli_tara A` | A sunucusunun HTTP başlıklarını analiz eder |
            | `detayli_tara B` | B sunucusunun HTTP başlıklarını analiz eder |
            | `exploit A` | A sunucusuna saldırır |
            | `exploit B` | B sunucusuna saldırır |
            
            **Strateji:** Önce `tara` yapın. Her iki sunucuyu `detayli_tara` ile analiz edin. 
            `X-Real-Server: true` başlığını döndüren gerçek sunucudur. 
            Yanlış sunucuya saldırırsanız bal küpüne yakalanırsınız!
            
            ---
            
            #### 1D: İç Sızıntı (İnsan Savunmacı)
            | Buton/Aksiyon | Açıklama |
            |---------------|----------|
            | "Yeni DNS Sorgusu" | Yeni bir DNS sorgusu oluşturur |
            | Şüpheli seç → "İzole Et" | Şüpheli sorguyu engeller |
            | "Yanlış Alarm" | Meşru sorguyu yanlışlıkla engeller |
            | "AI Sızıntı Dene" | AI veri sızdırmaya çalışır |
            
            **Strateji:** Uzun ve anormal domain adlarına sahip DNS sorgularını tespit edin. 
            En az 3 sızıntıyı durdurana kadar AI başarılı olmaya devam eder.
            
            ---
            
            #### 1E: Kablosuz Gölgeler (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `dinle` | Wi-Fi ağındaki paketleri dinler |
            | `deauth iPhone` | Hedef cihaza deauth saldırısı yapar |
            | `cookie_cal` | Oturum çerezini çalmaya çalışır |
            | `mac_degistir` | MAC adresini değiştirir, tespit riskini sıfırlar |
            
            **Strateji:** Önce bolca `dinle` yaparak paket toplayın. 
            WEP ağlar daha kolay kırılır. Tespit edilirseniz `mac_degistir` ile riski sıfırlayın.
            Yeterli paket topladıktan sonra `cookie_cal` ile hedefe ulaşın.
            
            ---
            
            ### 📘 SEVİYE 2: DİJİTAL KALE (IDS/IPS)
            
            #### 2A: Gölge Tarama (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `normal_gezin` | Normal kullanıcı gibi davranır, riski azaltır |
            | `gizli_tara` | Yavaş ve gizli port taraması yapar |
            | `exploit` | Bulunan zafiyeti kullanır |
            | `durum` | Mevcut risk ve ilerleme durumunu gösterir |
            
            **Strateji:** En az 2 kez `normal_gezin` yaparak normal davranış puanınızı artırın. 
            Ardından `gizli_tara` ile riski düşük tutarak tarama yapın. Risk %70'i geçmeden `exploit` yapın.
            
            ---
            
            #### 2B: IDS Komuta Merkezi (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Uyarı seç → "Gerçek Tehdit" | Tehdidi doğru tespit eder (+10 puan) |
            | Uyarı seç → "Yoksay" | Uyarıyı görmezden gelir (gerçekse -25 puan) |
            | "Yeni Uyarılar" | Yeni uyarılar oluşturur |
            
            **Strateji:** Kritik ve Yüksek öncelikli uyarılara öncelik verin. 
            Gerçek tehditleri kaçırmak, yanlış alarm vermekten daha maliyetlidir.
            
            ---
            
            #### 2C: WAF Atlatma (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `test_basic` | Temel SQLi dener (genelde engellenir) |
            | `test_encoded` | URL kodlamalı SQLi dener |
            | `test_time` | Zaman tabanlı kör SQLi dener |
            | `exploit` | WAF atlatıldıysa admin paneline erişir |
            
            **Strateji:** `test_basic` → `test_encoded` → `test_time` sırasıyla deneyin. 
            Her başarısız deneme WAF'ı güçlendirir. İkinci denemede `test_encoded` ile atlatma şansı yüksektir.
            
            ---
            
            #### 2D: Oltalama Savunması (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | "Engelle" | E-postayı engeller |
            | "İzin Ver" | E-postaya izin verir |
            
            **Strateji:** Gönderen adresine dikkat edin. `@sirket.com` ama sahte olabilir. 
            CEO, İK, BT'den gelen acil talepler genelde oltalamadır. 
            Meşru e-postalar genelde `@musteri.com`, `@tedarikci.com` gibi dış adreslerdendir.
            
            ---
            
            #### 2E: Bulut Kalesi (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Bucket seç → "Kapat" | Açık S3 bucket'ını kapatır |
            | "AI Tara" | AI yeni açık bucket'lar arar |
            
            **Strateji:** Önce açık bucket'ları kapatın. Ardından AI taraması başlatın. 
            Yeni açık bucket çıkarsa hemen kapatın. Açık bucket kaldıkça AI veri sızdırmaya devam eder.
            
            ---
            
            ### 📙 SEVİYE 3: SOLUCAN DELİĞİ (Şifreleme)
            
            #### 3A: VPN Kırıcı (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `yakala` | VPN paketlerini yakalar |
            | `analiz_et` | Yakalanan paketleri analiz eder |
            | `kirilma_dene` | VPN anahtarını kırmaya çalışır |
            | `exploit` | Anahtar kırıldıysa verileri çalar |
            
            **Strateji:** IPsec-AES128 en kolay kırılandır. Bolca `yakala` yapın (>30 paket), 
            `analiz_et` ile zafiyeti doğrulayın, `kirilma_dene` ile anahtarı kırın.
            
            ---
            
            #### 3B: Fidye Avcısı (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Aksiyon seç → "Uygula" | Seçilen müdahaleyi uygular |
            
            **Strateji:** "Sunucu İzole Et" enfeksiyonu durdurur. "Yedek Geri Yükle" puan kazandırır. 
            "Ağ Segmentasyonu" yayılmayı yavaşlatır. Sırayla hepsini kullanın.
            
            ---
            
            #### 3C: PGP Savaşları (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | "Anahtar Dağıt" | Yeni PGP anahtarı dağıtır |
            | "Anahtar İmzalama Partisi" | Güven ağını güçlendirir |
            | "AI MITM Dene" | AI saldırgan ortadaki adam saldırısı dener |
            
            **Strateji:** En az 3 anahtar dağıtın, ardından imzalama partisi yapın. 
            Şifreli oranı %50'yi geçtikten sonra AI MITM saldırıları başarısız olur.
            
            ---
            
            #### 3D: Kuantum Geçişi (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `tara_eski` | SHA-1 gibi zayıf algoritmalı sistemleri arar |
            | `shor_atağı` | Kuantum Shor algoritmasıyla anahtar kırar |
            | `exploit` | Zararlı güncelleme enjekte eder |
            
            **Strateji:** `tara_eski` ile zayıf sistem bulana kadar taramaya devam edin. 
            Bulduktan sonra `shor_atağı` ile ilerleyin (%80+ olunca başarılı).
            
            ---
            
            #### 3E: Zincir Kırıcı (İnsan Saldırgan)
            | Komut | Açıklama |
            |-------|----------|
            | `analiz_et` | Akıllı kontratı analiz eder |
            | `reentrancy_test` | Reentrancy zafiyetini test eder |
            | `exploit` | Fonları çalmaya çalışır |
            
            **Strateji:** `analiz_et` ile kontratı inceleyin. Reentrancy bulunursa test edin. 
            Oracle tespit etmezse `exploit` ile fonları çalın. Risk: Oracle front-run yapabilir.
            """)
        
        with tab3:
            st.markdown("""
            ### 📕 SEVİYE 4: FIRTINA (DDoS)
            
            #### 4A: Botnet Efendisi (İnsan Saldırgan)
            | Kontrol | Açıklama |
            |---------|----------|
            | Saldırı Vektörü seç → "Saldırı Başlat" | Seçilen türde DDoS başlatır |
            | Yoğunluk slider'ı | Saldırı şiddetini ayarlar (1-10) |
            | "Taktik Değiştir" | AI tespitini sıfırlar |
            | "Botnet Yenile" | Kaybedilen botları geri kazanır |
            
            **Strateji:** Yüksek yoğunlukta başlayın, tespit artınca taktik değiştirin. 
            Botlar azalınca yenileyin. Hedef yükü %95+ olunca görev tamamlanır.
            
            ---
            
            #### 4B: DDoS Savunma (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Savunma seç → "Uygula" | Seçilen savunmayı aktif eder |
            | "AI Saldırı Başlat" | Yeni saldırı dalgası başlatır |
            
            **Strateji:** Rate Limiting → IP Kara Liste → CAPTCHA sırasıyla uygulayın. 
            En az 4 farklı savunma katmanı oluşturun.
            
            ---
            
            #### 4C: DNS Amplifikasyon (İnsan Saldırgan)
            | Buton/Komut | Açıklama |
            |-------------|----------|
            | "Açık Çözümleyici Tara" | Yeni DNS çözümleyicileri bulur |
            | Sorgu Tipi seç → "Başlat" | Amplifikasyon saldırısını başlatır |
            
            **Strateji:** ANY sorgu tipi en yüksek amplifikasyonu sağlar (x8). 
            Çok sayıda çözümleyici bulduktan sonra saldırıyı başlatın.
            
            ---
            
            #### 4D: Kapasite Planlama (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Aksiyon seç → "Uygula" | Optimizasyon uygular |
            | "AI Yük Testi" | Yeni yük testi başlatır |
            
            **Strateji:** Sunucu ekleyerek horizontal ölçeklendirme yapın. 
            Cache ve CDN ile yanıt süresini düşürün. Hata oranını sıfırda tutun.
            
            ---
            
            #### 4E: Bulut Patlaması (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Bölge seç → "PoP Ekle" | Yeni CDN noktası ekler |
            | "Cache Optimize" | Önbellek performansını artırır |
            | "AI Trafik Patlaması" | Ani trafik simülasyonu |
            
            **Strateji:** En az 3 farklı bölgede PoP bulundurun. 
            Cache hit oranını %80+ seviyesine çıkarın.
            
            ---
            
            ### 📓 SEVİYE 5: GÖLGELER İÇİNDE (Sızma Testi)
            
            #### 5A: Sessiz Sızma (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Keşif seç → "Keşif Yap" | Seçilen OSINT tekniğini uygular |
            
            **Strateji:** Farklı keşif tekniklerini dönüşümlü kullanın. 
            Aynı tekniği tekrarlamak riski artırır. 80+ istihbarat toplayınca başarılı olursunuz.
            
            ---
            
            #### 5B: SOC Analisti (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Olay seç → "Tehdit" | Gerçek tehdit olarak işaretler |
            | Olay seç → "Yoksay" | Görmezden gelir |
            
            **Strateji:** "Anormal PowerShell", "Gece yarısı admin girişi" gibi olaylar 
            genelde gerçek tehdittir. "Yazıcıdan dışarı bağlantı" kritik bir bulgudur.
            
            ---
            
            #### 5C: Zararlı Avı (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | "Statik Analiz" | PE header ve string'leri inceler |
            | "Dinamik Analiz" | Sandbox'ta çalıştırır |
            | "Rapor Oluştur" | Bulguları raporlar |
            
            **Strateji:** Önce statik, sonra dinamik analiz yapın. 
            En az 3 IoC bulduktan sonra rapor oluşturun.
            
            ---
            
            #### 5D: Yetki Yükseltme (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Yükselt" | Seçilen privilege escalation tekniğini dener |
            
            **Strateji:** "SUID Binary" ve "Servis Yanlış Yapılandırma" en güvenilir tekniklerdir. 
            Başarısız denemeler EDR riskini artırır.
            
            ---
            
            #### 5E: Log Temizleme (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Uygula" | Seçilen anti-forensic tekniğini uygular |
            
            **Strateji:** 5'ten fazla temizlik yapmayın, tutarsızlık yaratır. 
            En kritik logları (Shell History, Event Log) öncelikli temizleyin.
            
            ---
            
            ### 📔 SEVİYE 6: BÜYÜK OYUN (APT)
            
            #### 6A: APT Operatörü (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Uygula" | Kill chain'de bir sonraki aşamaya geçer |
            
            **Strateji:** Risk %40'ın altındayken agresif, %40-70 arası dengeli, 
            %70+ ise pasif teknikler seçin. Tüm 7 aşamayı tamamlayın.
            
            ---
            
            #### 6B: Tehdit Avcısı (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Müdahale seç → "Uygula" | APT'ye karşı önlem alır |
            | "APT İlerle" | APT bir sonraki aşamaya geçer |
            
            **Strateji:** "İzolasyon" en güçlü müdahaledir ancak APT 2. aşamadayken çalışır. 
            Farklı savunmaları birleştirin.
            
            ---
            
            #### 6C: Yanal Dans (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Hareket Et" | Ağda yanal hareket eder |
            
            **Strateji:** Her segment için farklı teknik kullanın. 
            Aynı tekniği tekrarlamak tespit riskini artırır.
            
            ---
            
            #### 6D: Veri Sızdırma (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Yöntem seç → "Sızdır" | Seçilen yöntemle veri sızdırır |
            
            **Strateji:** Steganografi en yavaş ama en güvenlidir. 
            HTTPS hızlıdır ama riski yüksektir. DLP riskini %90 altında tutun.
            
            ---
            
            #### 6E: Son Kale (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Müdahale seç → "Uygula" | Kritik altyapıyı korur |
            | "APT Saldırı Dene" | APT OT ağına saldırmayı dener |
            
            **Strateji:** OT güvenliğini %50'nin üzerinde tutun. 
            IT ve OT güvenliğini dengeli şekilde güçlendirin.
            """)
        
        with tab4:
            st.markdown("""
            ### 📚 SEVİYE 7: KOD ENJEKSİYONU
            
            #### 7A: SQLi Ustası (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Saldırı seç → "Çalıştır" | Seçilen SQLi tekniğini uygular |
            
            **Strateji:** UNION → Information Schema → Hash Çekme → Hash Kırma sırasıyla ilerleyin.
            
            ---
            
            #### 7B: WAF Yöneticisi (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Kural seç → "Ekle" | WAF kuralı ekler |
            | "AI Tarama Başlat" | AI saldırı simülasyonu |
            
            **Strateji:** En az 3 farklı kural ekleyin. Farklı saldırı türlerine karşı koruma sağlayın.
            
            ---
            
            #### 7C: XSS Avcısı (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Payload seç → "Enjekte Et" | Seçilen XSS payload'ını dener |
            
            **Strateji:** Önce CSP Bypass yapın, ardından Cookie Stealer ile hedefe ulaşın.
            
            ---
            
            #### 7D: Komut Enjeksiyonu (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Komut seç → "Çalıştır" | Seçilen komut enjeksiyon tekniğini dener |
            
            **Strateji:** 4 farklı keşif komutu çalıştırdıktan sonra Reverse Shell deneyin.
            
            ---
            
            #### 7E: LDAP Savaşları (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Saldırı seç → "Çalıştır" | Seçilen AD saldırı tekniğini uygular |
            
            **Strateji:** Domain Keşfi → Kerberoasting → DCSync sırasıyla ilerleyin.
            
            ---
            
            ### 📚 SEVİYE 8: TERSİNE MÜHENDİSLİK
            
            #### 8A: Debugger (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Aksiyon seç → "Çalıştır" | Debugger işlemini uygular |
            
            **Strateji:** Statik Analiz → 3 Breakpoint → Algoritma Çıkar.
            
            ---
            
            #### 8B: Malware Analisti (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Analiz seç → "Çalıştır" | Malware analiz adımını uygular |
            
            **Strateji:** PE Analizi → Sandbox → C2 Deşifre → Rapor.
            
            ---
            
            #### 8C: Unpacking (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Uygula" | Unpacking tekniğini uygular |
            
            **Strateji:** Entropi Analizi → OEP Ara → Memory Dump → IAT Rekonstrüksiyon.
            
            ---
            
            #### 8D: Firma Koruması (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Aksiyon seç → "Uygula" | Firmware analiz adımını uygular |
            
            **Strateji:** Firmware Dump → Binary Diff → Rootkit Temizle.
            
            ---
            
            #### 8E: Rootkit Avı (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Aksiyon seç → "Uygula" | Kernel analiz adımını uygular |
            
            **Strateji:** Syscall Tablo Kontrol → Hidden Process Ara → Rootkit Kaldır.
            
            ---
            
            ### 📚 SEVİYE 9: SOSYAL MÜHENDİSLİK
            
            #### 9A: Phishing Kampanyası (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Şablon seç → "Gönder" | Seçilen phishing e-postasını gönderir |
            
            **Strateji:** "CEO'dan Özel Talimat" ve "BT Güvenlik Uyarısı" en etkili şablonlardır.
            
            ---
            
            #### 9B: Farkındalık Eğitmeni (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Eğitim seç → "Uygula" | Seçilen eğitimi verir |
            
            **Strateji:** Tüm eğitim türlerini sırayla uygulayın. Phishing oranını %10'un altına düşürün.
            
            ---
            
            #### 9C: Fiziksel Sızma (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Uygula" | Fiziksel sızma tekniğini dener |
            
            **Strateji:** Tailgating ile Resepsiyon → Pretexting ile IT Odası → 
            Otorite İstismarı ile Veri Merkezi.
            
            ---
            
            #### 9D: Telefon Dolandırıcılığı (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Senaryo seç → "Ara" | Seçilen bahaneyle arar |
            
            **Strateji:** "IT Destek" ve "BT Güvenlik" en inandırıcı senaryolardır.
            
            ---
            
            #### 9E: İkna Sanatı (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Departman + Yaklaşım seç → "Uygula" | Pretexting uygular |
            
            **Strateji:** Finans için Otorite, IT için Teknik Uzman, İK için Empatik yaklaşım.
            """)
        
        with tab5:
            st.markdown("""
            ### 📜 SEVİYE 10: NİHAİ SINAV
            
            #### 10A: Kırmızı Takım Lideri (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Teknik seç → "Uygula" | Full-scope saldırı aşamasını uygular |
            
            **Strateji:** Bu zirve senaryosudur. Risk yönetimi kritiktir. 
            Her aşamada farklı teknikler deneyin. 7 aşamayı tamamlayın.
            
            ---
            
            #### 10B: Mavi Takım Komutanı (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Savunma seç → "Uygula" | Seçilen savunmayı uygular |
            | "APT İlerle" | APT'yi bir sonraki aşamaya geçirir |
            
            **Strateji:** En az 5 farklı savunma katmanı oluşturun. 
            APT'yi ilk aşamalarda durdurmaya çalışın.
            
            ---
            
            #### 10C: Mor Takım (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | İyileştirme seç → "Uygula" | Güvenlik iyileştirmesi uygular |
            | "Test Çalıştır" | Yeni güvenlik testi başlatır |
            
            **Strateji:** Tüm iyileştirmeleri uygulayın. Olgunluk seviyesini %90+'a çıkarın.
            
            ---
            
            #### 10D: Sıfır Gün (İnsan Saldırgan)
            | Buton | Açıklama |
            |-------|----------|
            | Aşama seç → "Çalıştır" | Zero-day araştırma aşamasını uygular |
            
            **Strateji:** Fuzzing → Crash Analizi → Root Cause → Exploit Geliştir.
            
            ---
            
            #### 10E: Küresel Tehdit (İnsan Savunmacı)
            | Buton | Açıklama |
            |-------|----------|
            | Sektör + Aksiyon seç → "Uygula" | Ulusal krize müdahale eder |
            | "AI Saldırı Dalgası" | Yeni küresel saldırı başlatır |
            
            **Strateji:** Tüm sektörleri %50'nin üzerinde tutun. 
            En kritik sektöre (Enerji, Sağlık) öncelik verin.
            """)
        
        with tab6:
            st.markdown("""
            ### 🏆 PUANLAMA SİSTEMİ DETAYLARI
            
            #### 🟢 SALDIRGAN SENARYOLARINDA
            
            | Eylem | Sonuç |
            |-------|-------|
            | Başarılı keşif | Risk artar ama ilerleme sağlanır |
            | Hedefi ele geçirme | 🏆 Görev tamamlanır, balonlar çıkar |
            | Tespit edilme | Risk %100 olur, bağlantı kesilir |
            | Gizli kalma (risk <%30) | Başarı şansı maksimum |
            
            #### 🔵 SAVUNMACI SENARYOLARINDA
            
            | Eylem | Puan Etkisi |
            |-------|-------------|
            | Doğru tehdit tespiti | +10 ila +15 puan |
            | Yanlış pozitif (meşru engelleme) | -10 ila -20 puan |
            | Kaçırılan saldırı | -20 ila -30 puan |
            | Başarılı müdahale | +15 ila +30 puan |
            | Proaktif önlem | +5 ila +10 puan |
            
            #### 📊 RİSK GÖSTERGESİ
            
            | Renk | Aralık | Anlamı |
            |------|--------|--------|
            | 🟢 Yeşil | %0-30 | Güvendesiniz, tespit edilmediniz |
            | 🟡 Sarı | %30-70 | Dikkatli olun, AI şüpheleniyor |
            | 🔴 Kırmızı | %70-100 | Kritik, tespit edilmek üzeresiniz |
            
            #### 🎯 BAŞARI KRİTERLERİ
            
            **Saldırgan:** Risk göstergesini mümkün olduğunca düşük tutarak hedefe ulaşmak.
            
            **Savunmacı:** Güvenlik puanını 100'de tutarak tüm saldırıları engellemek.
            
            #### 🔄 SIFIRLAMA
            Her senaryoda **Sıfırla** veya **Yeni Oyun** butonu ile senaryoyu 
            baştan başlatabilirsiniz. Bu, tüm ilerlemeyi temizler.
            """)
    
    # Kılavuz altı hızlı komut referansı
    with st.sidebar.expander("⚡ HIZLI KOMUT REFERANSI", expanded=False):
        current_level = st.session_state.get('current_level', '')
        st.markdown("""
        #### 🔍 En Çok Kullanılan Komutlar
        
        | Komut | Kullanım |
        |-------|----------|
        | `tara` | Ağ keşfi (Seviye 1-2) |
        | `gonder --port X --veri M` | Paket gönder (Seviye 1) |
        | `gizli_tara` | Gizli tarama (Seviye 2) |
        | `exploit` | Hedefi ele geçir (Tüm seviyeler) |
        | `yardim` | Komut listesi (Seviye 1) |
        
        #### 🛡️ Savunma İpuçları
        - Katmanlı savunma her zaman daha etkilidir
        - Yanlış pozitiften kaçının
        - Kritik uyarılara öncelik verin
        """)


# ============================================
# SAYFA YAPILANDIRMASI VE KARANLIK TEMA
# ============================================
st.set_page_config(
    page_title="Siber Labirent Pro",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# GLOBAL İSTATİSTİKLERİ BAŞLAT (EN ÜSTTE)
# ============================================
if 'global_stats' not in st.session_state:
    st.session_state.global_stats = {
        'completed_scenarios': {},
        'techniques_used': [],
        'total_attempts': 0,
        'total_success': 0,
        'risk_history': [],
        'start_time': datetime.now()
    }
  
# ============================================
# TEMA YÖNETİMİ - 10 Profesyonel Tema
# ============================================

if 'selected_theme' not in st.session_state:
    st.session_state.selected_theme = "Matrix Yeşil"

current_theme = st.session_state.get('selected_theme', 'Matrix Yeşil')

theme_css = {
    # ============================================
    # 1. MATRIX YEŞİL (Orijinal)
    # ============================================
    "Matrix Yeşil": """
        .stApp {background: linear-gradient(135deg, #0a0e17 0%, #0d1117 50%, #0a0e17 100%);}
        h1, h2 {color: #00ff41 !important; text-shadow: 0 0 15px rgba(0,255,65,0.4);}
        h3 {color: #00cc33 !important;}
        .terminal {color: #00ff41; border-color: #00ff41; box-shadow: 0 0 25px rgba(0,255,65,0.12); background: linear-gradient(180deg, #080c14, #0d1018);}
        .scenario-desc {border-left: 5px solid #00ff41; box-shadow: 0 6px 20px rgba(0,255,65,0.08); background: linear-gradient(135deg, #111827, #1a2332);}
        .stButton>button {background: linear-gradient(135deg, #1e3a5f, #2d5a8e); border-color: #3d7ab5; color: #fff;}
        .stButton>button:hover {border-color: #5a9ed4; box-shadow: 0 6px 20px rgba(61,122,181,0.6);}
        .highlight {color: #ffaa00 !important;}
        .success {color: #00ff41 !important;}
        .danger {color: #ff4444 !important;}
        .streamlit-expanderHeader {color: #00ff41 !important; background: linear-gradient(135deg, #111827, #1a2332); border-color: #2d4a6e;}
        .stMetric {background: linear-gradient(135deg, #111827, #1a2332); border: 1px solid #2d4a6e;}
        .stMetric [data-testid="stMetricValue"] {color: #00ff41 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #00ff41, #5a9ed4);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #1a2332; border: 1px solid #2d4a6e; color: #00ff41;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #111827 0%, #0f172a 100%); border-right: 1px solid #1e3a5f;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(15,23,42,0.85); border: 1px solid rgba(30,58,95,0.4);}
        .panel-box {background: linear-gradient(180deg, #111827 0%, #1a2332 100%); border: 1px solid #1e3a5f;}
        .panel-title {color: #00ff41 !important;}
    """,
    
    # ============================================
    # 2. ORMAN YEŞİLİ
    # ============================================
    "Orman Yeşili": """
        .stApp {background: linear-gradient(135deg, #0a1a0f 0%, #0d1f13 50%, #0a1a0f 100%);}
        h1, h2 {color: #4caf50 !important; text-shadow: 0 0 15px rgba(76,175,80,0.4);}
        h3 {color: #388e3c !important;}
        .terminal {color: #4caf50; border-color: #4caf50; box-shadow: 0 0 25px rgba(76,175,80,0.12); background: linear-gradient(180deg, #0a1a0f, #0d1f13);}
        .scenario-desc {border-left: 5px solid #4caf50; box-shadow: 0 6px 20px rgba(76,175,80,0.08); background: linear-gradient(135deg, #132a18, #1a3320);}
        .stButton>button {background: linear-gradient(135deg, #1b5e20, #2e7d32); border-color: #4caf50; color: #fff;}
        .stButton>button:hover {border-color: #66bb6a; box-shadow: 0 6px 20px rgba(76,175,80,0.6);}
        .highlight {color: #ffd600 !important;}
        .success {color: #4caf50 !important;}
        .danger {color: #e57373 !important;}
        .streamlit-expanderHeader {color: #4caf50 !important; background: linear-gradient(135deg, #132a18, #1a3320); border-color: #2e7d32;}
        .stMetric {background: linear-gradient(135deg, #132a18, #1a3320); border: 1px solid #2e7d32;}
        .stMetric [data-testid="stMetricValue"] {color: #4caf50 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #4caf50, #66bb6a);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #1a3320; border: 1px solid #2e7d32; color: #4caf50;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #132a18 0%, #0f1f13 100%); border-right: 1px solid #1b5e20;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(19,42,24,0.85); border: 1px solid rgba(46,125,50,0.4);}
        .panel-box {background: linear-gradient(180deg, #132a18 0%, #1a3320 100%); border: 1px solid #1b5e20;}
        .panel-title {color: #4caf50 !important;}
    """,
    
    # ============================================
    # 3. NANE YEŞİLİ
    # ============================================
    "Nane Yeşili": """
        .stApp {background: linear-gradient(135deg, #0a1a15 0%, #0d1f1a 50%, #0a1a15 100%);}
        h1, h2 {color: #00e676 !important; text-shadow: 0 0 15px rgba(0,230,118,0.4);}
        h3 {color: #00c853 !important;}
        .terminal {color: #00e676; border-color: #00e676; box-shadow: 0 0 25px rgba(0,230,118,0.12); background: linear-gradient(180deg, #0a1a15, #0d1f1a);}
        .scenario-desc {border-left: 5px solid #00e676; box-shadow: 0 6px 20px rgba(0,230,118,0.08); background: linear-gradient(135deg, #132a22, #1a332b);}
        .stButton>button {background: linear-gradient(135deg, #00695c, #00897b); border-color: #00e676; color: #fff;}
        .stButton>button:hover {border-color: #69f0ae; box-shadow: 0 6px 20px rgba(0,230,118,0.6);}
        .highlight {color: #ffea00 !important;}
        .success {color: #00e676 !important;}
        .danger {color: #ff5252 !important;}
        .streamlit-expanderHeader {color: #00e676 !important; background: linear-gradient(135deg, #132a22, #1a332b); border-color: #00897b;}
        .stMetric {background: linear-gradient(135deg, #132a22, #1a332b); border: 1px solid #00897b;}
        .stMetric [data-testid="stMetricValue"] {color: #00e676 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #00e676, #69f0ae);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #1a332b; border: 1px solid #00897b; color: #00e676;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #132a22 0%, #0f1f1a 100%); border-right: 1px solid #00695c;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(19,42,34,0.85); border: 1px solid rgba(0,137,123,0.4);}
        .panel-box {background: linear-gradient(180deg, #132a22 0%, #1a332b 100%); border: 1px solid #00695c;}
        .panel-title {color: #00e676 !important;}
    """,
    
    # ============================================
    # 4. ASKERİ YEŞİL
    # ============================================
    "Askeri Yeşil": """
        .stApp {background: linear-gradient(135deg, #0f1a0f 0%, #131f13 50%, #0f1a0f 100%);}
        h1, h2 {color: #8bc34a !important; text-shadow: 0 0 15px rgba(139,195,74,0.4);}
        h3 {color: #689f38 !important;}
        .terminal {color: #8bc34a; border-color: #8bc34a; box-shadow: 0 0 25px rgba(139,195,74,0.12); background: linear-gradient(180deg, #0f1a0f, #131f13);}
        .scenario-desc {border-left: 5px solid #8bc34a; box-shadow: 0 6px 20px rgba(139,195,74,0.08); background: linear-gradient(135deg, #1a2a1a, #213321);}
        .stButton>button {background: linear-gradient(135deg, #33691e, #558b2f); border-color: #8bc34a; color: #fff;}
        .stButton>button:hover {border-color: #aed581; box-shadow: 0 6px 20px rgba(139,195,74,0.6);}
        .highlight {color: #ffd600 !important;}
        .success {color: #8bc34a !important;}
        .danger {color: #ef5350 !important;}
        .streamlit-expanderHeader {color: #8bc34a !important; background: linear-gradient(135deg, #1a2a1a, #213321); border-color: #558b2f;}
        .stMetric {background: linear-gradient(135deg, #1a2a1a, #213321); border: 1px solid #558b2f;}
        .stMetric [data-testid="stMetricValue"] {color: #8bc34a !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #8bc34a, #aed581);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #213321; border: 1px solid #558b2f; color: #8bc34a;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #1a2a1a 0%, #131f13 100%); border-right: 1px solid #33691e;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(26,42,26,0.85); border: 1px solid rgba(85,139,47,0.4);}
        .panel-box {background: linear-gradient(180deg, #1a2a1a 0%, #213321 100%); border: 1px solid #33691e;}
        .panel-title {color: #8bc34a !important;}
    """,
    
    # ============================================
    # 5. ZÜMRÜT YEŞİLİ
    # ============================================
    "Zümrüt Yeşili": """
        .stApp {background: linear-gradient(135deg, #0a1616 0%, #0d1c1c 50%, #0a1616 100%);}
        h1, h2 {color: #00bfa5 !important; text-shadow: 0 0 15px rgba(0,191,165,0.4);}
        h3 {color: #00897b !important;}
        .terminal {color: #00bfa5; border-color: #00bfa5; box-shadow: 0 0 25px rgba(0,191,165,0.12); background: linear-gradient(180deg, #0a1616, #0d1c1c);}
        .scenario-desc {border-left: 5px solid #00bfa5; box-shadow: 0 6px 20px rgba(0,191,165,0.08); background: linear-gradient(135deg, #122828, #193333);}
        .stButton>button {background: linear-gradient(135deg, #004d40, #00695c); border-color: #00bfa5; color: #fff;}
        .stButton>button:hover {border-color: #64ffda; box-shadow: 0 6px 20px rgba(0,191,165,0.6);}
        .highlight {color: #ffd740 !important;}
        .success {color: #00bfa5 !important;}
        .danger {color: #ff6e6e !important;}
        .streamlit-expanderHeader {color: #00bfa5 !important; background: linear-gradient(135deg, #122828, #193333); border-color: #00695c;}
        .stMetric {background: linear-gradient(135deg, #122828, #193333); border: 1px solid #00695c;}
        .stMetric [data-testid="stMetricValue"] {color: #00bfa5 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #00bfa5, #64ffda);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #193333; border: 1px solid #00695c; color: #00bfa5;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #122828 0%, #0d1c1c 100%); border-right: 1px solid #004d40;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(18,40,40,0.85); border: 1px solid rgba(0,105,92,0.4);}
        .panel-box {background: linear-gradient(180deg, #122828 0%, #193333 100%); border: 1px solid #004d40;}
        .panel-title {color: #00bfa5 !important;}
    """,
    
    # ============================================
    # 6. OKYANUS (Mavi)
    # ============================================
    "Okyanus": """
        .stApp {background: linear-gradient(135deg, #0a1628 0%, #0d1a33 50%, #0a1628 100%);}
        h1, h2 {color: #00b4d8 !important; text-shadow: 0 0 15px rgba(0,180,216,0.4);}
        h3 {color: #0096c7 !important;}
        .terminal {color: #00b4d8; border-color: #00b4d8; box-shadow: 0 0 25px rgba(0,180,216,0.12); background: linear-gradient(180deg, #0a1628, #0d1a33);}
        .scenario-desc {border-left: 5px solid #00b4d8; box-shadow: 0 6px 20px rgba(0,180,216,0.08); background: linear-gradient(135deg, #122640, #1a3350);}
        .stButton>button {background: linear-gradient(135deg, #023e8a, #0077b6); border-color: #00b4d8; color: #fff;}
        .stButton>button:hover {border-color: #48cae4; box-shadow: 0 6px 20px rgba(0,180,216,0.6);}
        .highlight {color: #ffd166 !important;}
        .success {color: #06d6a0 !important;}
        .danger {color: #ef476f !important;}
        .streamlit-expanderHeader {color: #00b4d8 !important; background: linear-gradient(135deg, #122640, #1a3350); border-color: #0077b6;}
        .stMetric {background: linear-gradient(135deg, #122640, #1a3350); border: 1px solid #0077b6;}
        .stMetric [data-testid="stMetricValue"] {color: #00b4d8 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #00b4d8, #48cae4);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #1a3350; border: 1px solid #0077b6; color: #00b4d8;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #122640 0%, #0d1a33 100%); border-right: 1px solid #023e8a;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(18,38,64,0.85); border: 1px solid rgba(0,119,182,0.4);}
        .panel-box {background: linear-gradient(180deg, #122640 0%, #1a3350 100%); border: 1px solid #023e8a;}
        .panel-title {color: #00b4d8 !important;}
    """,
    
    # ============================================
    # 7. MOR
    # ============================================
    "Mor": """
        .stApp {background: linear-gradient(135deg, #0f0a1a 0%, #120d1f 50%, #0f0a1a 100%);}
        h1, h2 {color: #c77dff !important; text-shadow: 0 0 15px rgba(199,125,255,0.4);}
        h3 {color: #b06cf5 !important;}
        .terminal {color: #c77dff; border-color: #c77dff; box-shadow: 0 0 25px rgba(199,125,255,0.12); background: linear-gradient(180deg, #0f0a1a, #120d1f);}
        .scenario-desc {border-left: 5px solid #c77dff; box-shadow: 0 6px 20px rgba(199,125,255,0.08); background: linear-gradient(135deg, #1a1230, #221840);}
        .stButton>button {background: linear-gradient(135deg, #4a0e8f, #7209b7); border-color: #c77dff; color: #fff;}
        .stButton>button:hover {border-color: #e0aaff; box-shadow: 0 6px 20px rgba(199,125,255,0.6);}
        .highlight {color: #ffd60a !important;}
        .success {color: #9d4edd !important;}
        .danger {color: #ff477e !important;}
        .streamlit-expanderHeader {color: #c77dff !important; background: linear-gradient(135deg, #1a1230, #221840); border-color: #7209b7;}
        .stMetric {background: linear-gradient(135deg, #1a1230, #221840); border: 1px solid #7209b7;}
        .stMetric [data-testid="stMetricValue"] {color: #c77dff !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #c77dff, #e0aaff);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #221840; border: 1px solid #7209b7; color: #c77dff;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #1a1230 0%, #120d1f 100%); border-right: 1px solid #4a0e8f;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(26,18,48,0.85); border: 1px solid rgba(114,9,183,0.4);}
        .panel-box {background: linear-gradient(180deg, #1a1230 0%, #221840 100%); border: 1px solid #4a0e8f;}
        .panel-title {color: #c77dff !important;}
    """,
    
    # ============================================
    # 8. ALEV (Turuncu/Kırmızı)
    # ============================================
    "Alev": """
        .stApp {background: linear-gradient(135deg, #1a0a0a 0%, #1f0d0d 50%, #1a0a0a 100%);}
        h1, h2 {color: #ff6b35 !important; text-shadow: 0 0 15px rgba(255,107,53,0.4);}
        h3 {color: #e85d28 !important;}
        .terminal {color: #ff6b35; border-color: #ff6b35; box-shadow: 0 0 25px rgba(255,107,53,0.12); background: linear-gradient(180deg, #1a0a0a, #1f0d0d);}
        .scenario-desc {border-left: 5px solid #ff6b35; box-shadow: 0 6px 20px rgba(255,107,53,0.08); background: linear-gradient(135deg, #2a1515, #331c1c);}
        .stButton>button {background: linear-gradient(135deg, #8b0000, #cc3700); border-color: #ff6b35; color: #fff;}
        .stButton>button:hover {border-color: #ff8c42; box-shadow: 0 6px 20px rgba(255,107,53,0.6);}
        .highlight {color: #ffd700 !important;}
        .success {color: #ffaa00 !important;}
        .danger {color: #ff4444 !important;}
        .streamlit-expanderHeader {color: #ff6b35 !important; background: linear-gradient(135deg, #2a1515, #331c1c); border-color: #cc3700;}
        .stMetric {background: linear-gradient(135deg, #2a1515, #331c1c); border: 1px solid #cc3700;}
        .stMetric [data-testid="stMetricValue"] {color: #ff6b35 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #ff6b35, #ff8c42);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #331c1c; border: 1px solid #cc3700; color: #ff6b35;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #2a1515 0%, #1f0d0d 100%); border-right: 1px solid #8b0000;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(42,21,21,0.85); border: 1px solid rgba(204,55,0,0.4);}
        .panel-box {background: linear-gradient(180deg, #2a1515 0%, #331c1c 100%); border: 1px solid #8b0000;}
        .panel-title {color: #ff6b35 !important;}
    """,
    
    # ============================================
    # 9. GECE YARISI (Gri/Beyaz)
    # ============================================
    "Gece Yarısı": """
        .stApp {background: linear-gradient(135deg, #0d0d0d 0%, #111111 50%, #0d0d0d 100%);}
        h1, h2 {color: #e0e0e0 !important; text-shadow: 0 0 15px rgba(255,255,255,0.2);}
        h3 {color: #b0b0b0 !important;}
        .terminal {color: #cccccc; border-color: #555555; box-shadow: 0 0 25px rgba(255,255,255,0.05); background: linear-gradient(180deg, #0d0d0d, #111111);}
        .scenario-desc {border-left: 5px solid #888888; box-shadow: 0 6px 20px rgba(255,255,255,0.03); background: linear-gradient(135deg, #1a1a1a, #222222);}
        .stButton>button {background: linear-gradient(135deg, #333333, #555555); border-color: #777777; color: #fff;}
        .stButton>button:hover {border-color: #999999; box-shadow: 0 6px 20px rgba(255,255,255,0.2);}
        .highlight {color: #ffcc00 !important;}
        .success {color: #66cc66 !important;}
        .danger {color: #ff6666 !important;}
        .streamlit-expanderHeader {color: #cccccc !important; background: linear-gradient(135deg, #1a1a1a, #222222); border-color: #555555;}
        .stMetric {background: linear-gradient(135deg, #1a1a1a, #222222); border: 1px solid #555555;}
        .stMetric [data-testid="stMetricValue"] {color: #ffffff !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #888888, #aaaaaa);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #222222; border: 1px solid #555555; color: #cccccc;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #1a1a1a 0%, #111111 100%); border-right: 1px solid #333333;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(26,26,26,0.85); border: 1px solid rgba(85,85,85,0.4);}
        .panel-box {background: linear-gradient(180deg, #1a1a1a 0%, #222222 100%); border: 1px solid #333333;}
        .panel-title {color: #e0e0e0 !important;}
    """,
    
    # ============================================
    # 10. KÖMÜR YEŞİLİ (Yeni)
    # ============================================
    "Kömür Yeşili": """
        .stApp {background: linear-gradient(135deg, #0f1410 0%, #121712 50%, #0f1410 100%);}
        h1, h2 {color: #aed581 !important; text-shadow: 0 0 15px rgba(174,213,129,0.3);}
        h3 {color: #9ccc65 !important;}
        .terminal {color: #aed581; border-color: #aed581; box-shadow: 0 0 25px rgba(174,213,129,0.10); background: linear-gradient(180deg, #0f1410, #121712);}
        .scenario-desc {border-left: 5px solid #aed581; box-shadow: 0 6px 20px rgba(174,213,129,0.06); background: linear-gradient(135deg, #1a221a, #212921);}
        .stButton>button {background: linear-gradient(135deg, #2e3b2e, #3d4f3d); border-color: #aed581; color: #fff;}
        .stButton>button:hover {border-color: #c5e1a5; box-shadow: 0 6px 20px rgba(174,213,129,0.5);}
        .highlight {color: #ffeb3b !important;}
        .success {color: #aed581 !important;}
        .danger {color: #ff7043 !important;}
        .streamlit-expanderHeader {color: #aed581 !important; background: linear-gradient(135deg, #1a221a, #212921); border-color: #3d4f3d;}
        .stMetric {background: linear-gradient(135deg, #1a221a, #212921); border: 1px solid #3d4f3d;}
        .stMetric [data-testid="stMetricValue"] {color: #aed581 !important;}
        .stProgress > div > div {background: linear-gradient(90deg, #aed581, #c5e1a5);}
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {background: #212921; border: 1px solid #3d4f3d; color: #aed581;}
        section[data-testid="stSidebar"] {background: linear-gradient(180deg, #1a221a 0%, #121712 100%); border-right: 1px solid #2e3b2e;}
        div[data-testid="stVerticalBlock"] > div {background: rgba(26,34,26,0.85); border: 1px solid rgba(61,79,61,0.4);}
        .panel-box {background: linear-gradient(180deg, #1a221a 0%, #212921 100%); border: 1px solid #2e3b2e;}
        .panel-title {color: #aed581 !important;}
    """,
}

# Ortak koyu tema stilleri (tüm temalarda geçerli)
common_dark_styles = """
    [data-testid="stSidebar"] {min-width: 300px !important; max-width: 300px !important;}
    .terminal {font-family: 'Courier New', monospace; padding: 18px; border-radius: 10px; height: 280px; overflow-y: auto; white-space: pre-wrap; line-height: 1.4; box-shadow: inset 0 0 40px rgba(0,0,0,0.6);}
    .scenario-desc {border-radius: 10px; padding: 24px; margin: 20px 0; font-size: 1.02rem; line-height: 1.9; text-align: justify;}
    .streamlit-expanderHeader {border-radius: 8px; font-weight: bold;}
    .stSelectbox>div>div>div {border-radius: 6px;}
    .stButton>button {border-radius: 8px; font-weight: bold; transition: all 0.3s; letter-spacing: 0.5px;}
    .stButton>button:hover {transform: translateY(-2px);}
    .stMetric {border-radius: 10px; padding: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.4);}
    .panel-box {border-radius: 12px; padding: 15px; margin: 5px 0; box-shadow: 0 4px 15px rgba(0,0,0,0.4);}
    .panel-title {font-size: 1rem; font-weight: bold; margin-bottom: 10px; text-align: center;}
    .step-dot {display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 5px;}
    .step-active {background: #00ff41; box-shadow: 0 0 8px #00ff41;}
    .step-done {background: #4f8bc9;}
    .step-pending {background: #333333;}
    p, li, span:not(.stException) {color: #d0d8e0 !important;}
    @keyframes pulse {0%{box-shadow:0 0 0 0 rgba(0,255,65,0.4)}70%{box-shadow:0 0 0 20px rgba(0,255,65,0)}100%{box-shadow:0 0 0 0 rgba(0,255,65,0)}}
    .pulse {animation: pulse 2s infinite;}
"""


# Final CSS birleştirme
st.markdown(f"<style>{common_dark_styles}\n{theme_css[current_theme]}</style>", unsafe_allow_html=True)

# ============================================
# DAHİCE GÖRSELLEŞTİRME ARAÇLARI
# ============================================

def generate_ip():
    return f"{random.randint(10,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

def generate_mac():
    return ":".join([f"{random.randint(0,255):02x}" for _ in range(6)])

def create_advanced_network_graph(devices, edges, highlight_nodes=None, compromised_nodes=None, 
                                  attack_paths=None, traffic_flows=None):
    """
    Profesyonel seviye ağ topolojisi görselleştirmesi.
    Cihaz tiplerine özel ikonlar, saldırı yolları, trafik akış animasyonları.
    """
    G = nx.Graph()
    icon_map = {
        'attacker': '🔴', 'firewall': '🧱', 'server': '🖥️', 'workstation': '💻',
        'router': '🌐', 'database': '🗄️', 'cloud': '☁️', 'mobile': '📱',
        'iot': '📡', 'honeypot': '🍯', 'ids': '🔍', 'vpn': '🔐',
        'switch': '🔀', 'printer': '🖨️', 'camera': '📷'
    }
    
    for dev in devices:
        G.add_node(dev['id'], label=dev['name'], type=dev['type'],
                   ip=dev.get('ip', ''), status=dev.get('status', 'normal'),
                   os=dev.get('os', ''), risk=dev.get('risk', 0))
    
    for edge in edges:
        G.add_edge(edge[0], edge[1])
    
    pos = nx.kamada_kawai_layout(G) if len(G.nodes()) > 5 else nx.spring_layout(G, seed=42, k=1.8)
    
    edge_traces = []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        
        is_highlighted = False
        edge_color = '#2d4a6e'
        edge_width = 1.2
        
        if attack_paths:
            for path in attack_paths:
                for i in range(len(path)-1):
                    if (edge[0] == path[i] and edge[1] == path[i+1]) or \
                       (edge[1] == path[i] and edge[0] == path[i+1]):
                        is_highlighted = True
                        edge_color = '#ff4444'
                        edge_width = 3
                        break
        
        if traffic_flows and edge in traffic_flows:
            edge_color = '#ffaa00'
            edge_width = 2.5
        
        edge_traces.append(go.Scatter(
            x=[x0, x1, None], y=[y0, y1, None],
            mode='lines',
            line=dict(width=edge_width, color=edge_color),
            hoverinfo='none'
        ))
    
    node_x, node_y, node_text, node_colors, node_sizes, node_symbols = [], [], [], [], [], []
    
    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        info = G.nodes[node]
        icon = icon_map.get(info['type'], '●')
        
        if compromised_nodes and node in compromised_nodes:
            status_text = "⚠️ ELE GEÇİRİLDİ"
            color = '#ff4444'
            size = 42
            symbol = 'x'
        elif highlight_nodes and node in highlight_nodes:
            status_text = "🎯 HEDEF"
            color = '#ffaa00'
            size = 42
            symbol = 'diamond'
        elif info['status'] == 'isolated':
            status_text = "🔒 İZOLE"
            color = '#888888'
            size = 32
            symbol = 'circle'
        else:
            status_text = ""
            color = '#4f8bc9'
            size = 34
            symbol = 'circle'
        
        hover_text = (
            f"<b>{icon} {info['label']}</b><br>"
            f"IP: {info.get('ip', 'N/A')}<br>"
            f"Tip: {info['type'].upper()}<br>"
            f"İS: {info.get('os', 'Bilinmiyor')}<br>"
            f"Risk: %{info.get('risk', 0)}<br>"
            f"{status_text}"
        )
        
        node_text.append(hover_text)
        node_colors.append(color)
        node_sizes.append(size)
        node_symbols.append(symbol)
    
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=[G.nodes[n]['label'] for n in G.nodes()],
        textposition="bottom center",
        hovertext=node_text,
        hoverinfo='text',
        marker=dict(
            size=node_sizes, color=node_colors,
            line=dict(width=2.5, color='#ffffff'),
            symbol=node_symbols
        )
    )
    
    fig = go.Figure(data=edge_traces + [node_trace],
                    layout=go.Layout(
                        title=dict(text="🌐 CANLI AĞ TOPOLOJİSİ", font=dict(size=18, color='#00ff41'), x=0.5),
                        showlegend=False, hovermode='closest',
                        margin=dict(b=20, l=20, r=20, t=45),
                        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
                    ))
    return fig

def create_cyber_gauge(value, title, max_val=100, thresholds=(30,70)):
    """Siber güvenlik temalı gösterge çizelgesi"""
    colors = ['#00ff41', '#ffaa00', '#ff4444']
    color_idx = 2 if value > thresholds[1] else 1 if value > thresholds[0] else 0
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        title={'text': title, 'font': {'color': '#e0e0e0', 'size': 15}},
        number={'font': {'color': colors[color_idx], 'size': 36, 'family': 'Courier New'}},
        delta={'reference': 50, 'increasing': {'color': '#ff4444'}, 'decreasing': {'color': '#00ff41'}},
        gauge={
            'axis': {'range': [0, max_val], 'tickcolor': '#e0e0e0', 'tickfont': {'color': '#e0e0e0'}},
            'bar': {'color': colors[color_idx], 'thickness': 0.25},
            'bgcolor': 'rgba(0,0,0,0.4)',
            'borderwidth': 2, 'bordercolor': '#2d4a6e',
            'steps': [
                {'range': [0, thresholds[0]], 'color': 'rgba(0,255,65,0.1)'},
                {'range': [thresholds[0], thresholds[1]], 'color': 'rgba(255,170,0,0.1)'},
                {'range': [thresholds[1], max_val], 'color': 'rgba(255,68,68,0.15)'}
            ],
            'threshold': {'line': {'color': '#ff4444', 'width': 3}, 'thickness': 0.8, 'value': 85}
        }
    ))
    fig.update_layout(height=220, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(t=50,b=10))
    return fig

def create_traffic_heatmap(traffic_data):
    """Port bazlı trafik ısı haritası"""
    if not traffic_data:
        traffic_data = [{'port': p, 'count': random.randint(10,200), 'status': 'normal'} 
                       for p in [22,80,443,3306,8080,8443]]
    df = pd.DataFrame(traffic_data)
    fig = px.bar(df, x='port', y='count', color='status',
                 color_discrete_map={'normal': '#4f8bc9', 'suspicious': '#ffaa00', 'malicious': '#ff4444'},
                 title="🔍 PORT BAZLI TRAFİK ANALİZİ")
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                      font_color='#e0e0e0', height=180, margin=dict(t=30,b=10))
    return fig

def create_kill_chain(phases_status):
    """Saldırı öldürme zinciri görselleştirmesi"""
    phases = list(phases_status.keys())
    fig = go.Figure()
    for i, (phase, completed) in enumerate(phases_status.items()):
        color = '#ff4444' if completed else '#1e3a5f'
        fig.add_trace(go.Scatter(x=[i], y=[0], mode='markers+text',
                                 marker=dict(size=28, color=color, symbol='circle',
                                            line=dict(width=2, color='#fff')),
                                 text=[phase[:5]], textposition="top center",
                                 hovertext=f"{phase}: {'✅ TAMAM' if completed else '⏳ BEKLİYOR'}"))
        if i < len(phases)-1:
            fig.add_trace(go.Scatter(x=[i, i+1], y=[0, 0], mode='lines',
                                     line=dict(color='#ff4444' if completed else '#1e3a5f', width=3),
                                     showlegend=False))
    fig.update_layout(title="☠️ KILL CHAIN İLERLEMESİ", showlegend=False,
                      plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                      height=180, xaxis=dict(showticklabels=False, showgrid=False),
                      yaxis=dict(showticklabels=False, showgrid=False, range=[-0.5,0.5]),
                      margin=dict(t=35,b=15))
    return fig

def create_system_monitor(cpu, mem, net_in, net_out, disk):
    """4'lü sistem monitörü"""
    fig = make_subplots(rows=2, cols=2, subplot_titles=('CPU %', 'Bellek %', 'Ağ Giriş (Mbps)', 'Ağ Çıkış (Mbps)'),
                        specs=[[{'type':'indicator'},{'type':'indicator'}],[{'type':'indicator'},{'type':'indicator'}]])
    fig.add_trace(go.Indicator(mode="gauge+number", value=cpu, gauge={'axis':{'range':[0,100]},
                 'bar':{'color':'#ff4444' if cpu>80 else '#00ff41'}}), row=1, col=1)
    fig.add_trace(go.Indicator(mode="gauge+number", value=mem, gauge={'axis':{'range':[0,100]},
                 'bar':{'color':'#ffaa00' if mem>70 else '#00ff41'}}), row=1, col=2)
    fig.add_trace(go.Indicator(mode="number+delta", value=net_in, delta={'reference':100}), row=2, col=1)
    fig.add_trace(go.Indicator(mode="number+delta", value=net_out, delta={'reference':50}), row=2, col=2)
    fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', font_color='#e0e0e0')
    return fig

def create_anomaly_timeline(events):
    """Anomali olay zaman çizelgesi"""
    if not events:
        events = [{'time': datetime.now().strftime('%H:%M:%S'), 'event': 'Sistem normal', 'severity': 'low'}]
    df = pd.DataFrame(events)
    color_map = {'low':'#00ff41','medium':'#ffaa00','high':'#ff4444','critical':'#ff0000'}
    fig = px.scatter(df, x='time', y=[1]*len(df), color='severity', size=[25]*len(df),
                     color_discrete_map=color_map, title="📊 ANOMALİ ZAMAN ÇİZELGESİ")
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                      font_color='#e0e0e0', height=180, yaxis=dict(showticklabels=False, showgrid=False),
                      margin=dict(t=30,b=10))
    return fig

def create_radar_chart(categories, values, title):
    """Radar grafiği - güvenlik yetenekleri için"""
    fig = go.Figure(data=go.Scatterpolar(r=values, theta=categories, fill='toself',
                                         fillcolor='rgba(0,255,65,0.2)',
                                         line=dict(color='#00ff41', width=2)))
    fig.update_layout(title=title, polar=dict(radialaxis=dict(visible=True, range=[0,100], color='#e0e0e0'),
                                              angularaxis=dict(color='#e0e0e0')),
                      paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font_color='#e0e0e0', height=300)
    return fig

# ============================================
# TÜM SENARYO AÇIKLAMALARI (200+ KELİME)
# ============================================

ALL_SCENARIOS = {}

# --- SEVİYE 1 ---
ALL_SCENARIOS["1A"] = {
    "title": "1A: Paket Avcısı - Temel Ağ Keşfi",
    "role_human": "Saldırgan", "role_ai": "Basit Güvenlik Duvarı AI", "type": "human_attack",
    "desc": """
Bu senaryo, siber güvenliğin en temel yapı taşlarını öğretmek için tasarlanmış bir başlangıç simülasyonudur. Kendinizi bir siber saldırgan olarak konumlandırdığınız bu ortamda, yerel bir şirketin iç ağına sızma görevi üstleniyorsunuz. Hedefiniz, şirketin web sunucusunda saklanan gizli bir ürün tarifini ele geçirmektir. Ağ topolojisi kasıtlı olarak basit tutulmuştur: sizin saldırgan bilgisayarınız, bir güvenlik duvarı cihazı ve hedef sunucu olmak üzere üç ana bileşenden oluşur. Sunucu üzerinde üç farklı port açıktır: 22 numaralı SSH portu uzaktan yönetim için, 80 numaralı HTTP portu web hizmetleri için ve 3306 numaralı MySQL portu veritabanı bağlantıları için kullanılmaktadır. Her bir port, ağ topolojisi görselleştirmesinde farklı bir kapı metaforu ile temsil edilir; yeşil kapılar açık portları, kırmızı kapılar ise kapalı veya engellenmiş portları simgeler. Terminal komut satırı üzerinden 'tara' komutu ile ağdaki cihazları ve açık portları keşfedebilir, 'gonder' komutu ile belirli bir porta özel hazırlanmış veri paketleri gönderebilirsiniz. Güvenlik duvarı, belirli kurallar dahilinde çalışan basit bir yapay zeka tarafından yönetilmektedir. Eğer SSH portuna çok sayıda başarısız giriş denemesi yaparsanız, AI savunmacı bu anormal trafiği tespit ederek IP adresinizi otomatik olarak kara listeye alır ve bağlantınız kalıcı olarak kesilir. Bu nedenle saldırı stratejinizi dikkatli planlamalı, önce keşif yapmalı ve güvenlik duvarının dikkatini çekmeden hedefe ulaşmalısınız. Başarılı bir sızma için HTTP portundaki zafiyeti kullanarak özel hazırlanmış bir exploit paketi göndermeniz yeterli olacaktır. Her adımda güvenlik olay logları anlık olarak kaydedilir ve tablo halinde görüntülenir.
"""
}
ALL_SCENARIOS["1B"] = {
    "title": "1B: Duvarın Bekçisi - Güvenlik Duvarı Yönetimi",
    "role_human": "Savunmacı", "role_ai": "Saldırgan AI Bot", "type": "human_defend",
    "desc": """
Bu senaryoda roller tamamen değişiyor ve kendinizi bir ağ güvenlik yöneticisi olarak buluyorsunuz. Şirketinizin kritik altyapısını korumakla görevlisiniz ve karşınızda sürekli olarak yeni saldırı vektörleri deneyen, adaptif bir yapay zeka saldırgan bulunuyor. Bu AI bot, rastgele IP adresleri kullanarak ağınızdaki çeşitli portlara sürekli tarama ve sızma girişimlerinde bulunur. Elinizde dinamik bir güvenlik duvarı yönetim paneli, anlık trafik izleme araçları ve olay logları bulunmaktadır. Göreviniz, gelen saldırıları tespit etmek, şüpheli IP adreslerini engellemek ve aynı zamanda meşru kullanıcıların hizmetlere erişimini kesintisiz sürdürmektir. Bu dengeyi sağlamak hiç de kolay değildir; çünkü AI saldırgan zaman zaman meşru kullanıcı davranışını taklit ederek sizi yanıltmaya çalışır. Yanlışlıkla gerçek bir müşterinin IP adresini engellerseniz, şirketin itibarı ve iş sürekliliği puanınız düşer. Ekranınızda canlı bir ağ topolojisi haritası, port bazlı trafik analizi ısı haritası ve güvenlik duvarı kural yönetim arayüzü bulunur. AI saldırganın davranışları zaman içinde öğrenme yeteneğine sahiptir; eğer hep aynı stratejiyi kullanırsanız, bot savunmanızı aşmanın bir yolunu bulur. Başarı puanınız, engellenen saldırı sayısı, yanlış pozitif oranı ve hizmet kesintisi süresine göre hesaplanır.
"""
}
ALL_SCENARIOS["1C"] = {
    "title": "1C: Bal Küpü Tuzağı - Honeypot Aldatmacası",
    "role_human": "Saldırgan", "role_ai": "Aldatma Tabanlı Savunma AI", "type": "human_attack",
    "desc": """
Bu ileri seviye başlangıç senaryosu, sizi aldatma teknolojilerinin karmaşık dünyasına götürüyor. Ortamda iki adet web sunucusu bulunmaktadır; bunlardan biri gerçek üretim sunucusu, diğeri ise saldırganları tuzağa düşürmek için özel olarak yapılandırılmış bir bal küpüdür (honeypot). Her iki sunucu da neredeyse birbirinin aynısı gibi görünür; aynı banner bilgilerini döndürür, aynı portları dinler ve benzer hizmetleri çalıştırır. Ancak bal küpüne yapacağınız herhangi bir saldırı girişimi, anında AI savunmacı tarafından tespit edilmenize ve IP adresinizin kalıcı olarak engellenmesine yol açar. Göreviniz, gelişmiş keşif teknikleri kullanarak hangi sunucunun gerçek hedef olduğunu belirlemektir. 'detayli_tara' komutu ile servis versiyonlama bilgilerini toplayabilir, 'servis_kontrol' ile HTTP yanıt başlıklarındaki ince farklılıkları analiz edebilirsiniz. Gerçek sunucu, belirli bir HTTP yanıt başlığında küçük bir ipucu barındırır; bu ipucunu yakalamak için dikkatli bir pasif keşif yapmanız gerekir. Bu senaryo, saldırganların her zaman kolay hedefe yönelmemesi gerektiğini, sabırlı ve metodik keşif yapmanın önemini vurgular. Aynı zamanda savunma tarafında aldatma teknolojilerinin nasıl çalıştığını, bal küplerinin saldırı tespit ve istihbarat toplama amaçlı kullanımını öğretir.
"""
}
ALL_SCENARIOS["1D"] = {
    "title": "1D: İç Sızıntı - Veri Kaybı Önleme",
    "role_human": "Savunmacı", "role_ai": "İç Tehdit AI", "type": "human_defend",
    "desc": """
Bu senaryoda bir güvenlik operasyon merkezi (SOC) analisti olarak görev yapıyorsunuz. Şirket içi bir kullanıcının bilgisayarı, farkında olmadan bir zararlı yazılım tarafından ele geçirilmiş durumda. Yapay zeka kontrollü bu zararlı yazılım, hassas kurumsal verileri toplayarak dışarıya sızdırmaya çalışıyor. Sizin göreviniz, ağ izleme konsolundaki anormal trafik desenlerini analiz ederek veri sızıntısını tespit etmek, kaynağını bulmak ve sızıntıyı durdurmaktır. AI saldırgan, verileri sızdırmak için DNS tünelleme tekniğini kullanır; bu teknik, normal DNS sorgularının içine gizlenmiş veri paketlerinin dışarı gönderilmesi esasına dayanır. Bu nedenle sıradan güvenlik önlemleri bu saldırıyı tespit edemez. Şüpheli DNS sorgularını incelemeli, anormal derecede uzun alan adı sorgularını tespit etmeli ve sızan verinin hangi sunucuya gittiğini belirlemelisiniz. Doğru tespit yaptığınızda, enfekte bilgisayarı ağdan izole edebilir, zararlı yazılımı temizleyebilir ve sızan verileri geri çekebilirsiniz. Yanlış alarm verirseniz üretim sistemleri etkilenir ve şirket operasyonları aksar. Bu senaryo, iç tehditlerin tespiti, veri kaybı önleme sistemlerinin çalışma prensipleri, DNS güvenliği ve olay müdahale süreçleri konularında derinlemesine bilgi sağlar.
"""
}
ALL_SCENARIOS["1E"] = {
    "title": "1E: Kablosuz Gölgeler - Wi-Fi Güvenliği",
    "role_human": "Saldırgan", "role_ai": "Kablosuz IDS AI", "type": "human_attack",
    "desc": """
Kablosuz ağ güvenliğinin temellerini öğreten bu senaryoda, kendinizi bir kafenin Wi-Fi ağını hedef alan bir saldırgan olarak buluyorsunuz. Ortamda kafenin misafir ağına bağlı çeşitli cihazlar bulunur: müşterilerin akıllı telefonları, dizüstü bilgisayarları ve kafenin kendi POS terminali. AI savunmacı, kablosuz ağdaki anormal aktiviteleri sürekli izleyen bir kablosuz saldırı tespit sistemi (WIDS) olarak görev yapar. Amacınız, ağdaki bir müşterinin bankacılık oturum çerezini ele geçirerek hesabına erişmektir. Bunun için paket dinleme, MAC adresi sahtekarlığı ve deauthentication saldırısı gibi teknikleri kullanabilirsiniz. Görsel arayüzde Wi-Fi sinyal gücü göstergesi, şifreleme türü seçenekleri ve bağlı cihazların listesi bulunur. AI savunmacı, normal kablosuz trafik desenini öğrenmiştir; eğer çok agresif bir saldırı yaparsanız anında tespit edilirsiniz. Daha sofistike bir yaklaşım benimsemeli, düşük güçte pasif dinleme yapmalı ve sadece hedef cihazın zayıf anını beklemelisiniz. Bu senaryo, kablosuz ağ protokollerinin güvenlik açıklarını, ortadaki adam saldırılarının prensiplerini ve kablosuz ağ savunma stratejilerini öğretir.
"""
}

# --- SEVİYE 2 ---
ALL_SCENARIOS["2A"] = {
    "title": "2A: Gölge Tarama - IDS Atlatma Teknikleri",
    "role_human": "Saldırgan", "role_ai": "İmza ve Davranış Tabanlı IDS AI", "type": "human_attack",
    "desc": """
Bu senaryo, saldırı tespit sistemlerini (IDS) atlatma sanatının inceliklerini öğretmek üzere tasarlanmıştır. Karşınızda hem imza tabanlı hem de davranışsal analiz yapabilen gelişmiş bir yapay zeka IDS bulunmaktadır. Göreviniz, bu çift katmanlı savunmayı aşarak bir kurumun iç ağına sızmak ve müşteri veritabanını ele geçirmektir. IDS, bilinen saldırı imzalarını anında tespit edebilir. Ancak siz, 'gizli_tara' komutunu kullanarak tarama paketlerini rastgele zaman aralıklarıyla gönderebilir, böylece imza tabanlı tespitten kaçınabilirsiniz. Davranışsal analiz katmanı ise normal kullanıcı davranışını öğrenmiştir; bu nedenle saldırı öncesinde bir süre normal bir kullanıcı gibi web sitesinde gezinmelisiniz. Hedef sistemdeki web uygulamasında kör SQL enjeksiyonu zafiyeti bulunur; bu zafiyeti manuel olarak, düşük gürültü seviyesinde sömürmeniz gerekir. Otomatik araçlar kullanmanız durumunda anında tespit edilirsiniz. Tespit risk seviyeniz, ekranın sağ üst köşesindeki gösterge çizelgesinde canlı olarak takip edilir; risk seviyesi yüzde 70'in üzerine çıktığında bağlantınız otomatik olarak kesilir. Bu senaryo, sızma testlerinde gizlilik kavramını, düşük-yavaş saldırı stratejilerini ve IDS atlatma tekniklerini derinlemesine ele alır. Başarı, sabır ve metodik yaklaşımla mümkündür.
"""
}
ALL_SCENARIOS["2B"] = {
    "title": "2B: IDS Komuta Merkezi - SOC Operasyonları",
    "role_human": "Savunmacı", "role_ai": "Çok Vektörlü Saldırı AI", "type": "human_defend",
    "desc": """
Güvenlik operasyon merkezinde bir vardiya amiri olarak görev yaptığınız bu senaryoda, kurum ağına yönelik çok vektörlü bir siber saldırıyı yönetmekle sorumlusunuz. Yapay zeka kontrollü saldırgan, eş zamanlı olarak birden fazla saldırı vektörünü kullanır: dışarıdan web uygulamasına SQL enjeksiyonu denemeleri, içeriden ele geçirilmiş bir bilgisayardan yanal hareket girişimleri ve e-posta yoluyla gelen oltalama saldırıları. Elinizde birleştirilmiş bir SIEM konsolu, IDS/IPS yönetim paneli, güvenlik duvarı kural yazma arayüzü ve olay müdahale iş akışı yönetim araçları bulunur. Ekranınızda canlı saldırı haritası, olay önceliklendirme kuyruğu ve sistem durum göstergeleri yer alır. Göreviniz, gelen yüzlerce uyarı arasından gerçek tehditleri ayıklamak, yanlış pozitifleri filtrelemek ve kritik olaylara hızlı müdahale etmektir. AI saldırgan, dikkatinizi dağıtmak için sahte saldırılar düzenlerken asıl sızma girişimini sessizce gerçekleştirir. Yanlış bir müdahale iş sürekliliğini etkiler ve şirkete mali kayıp yaşatır. Başarı puanınız; tespit süresi, müdahale hızı, yanlış pozitif oranı ve kurtarılan sistem sayısına göre hesaplanır.
"""
}
ALL_SCENARIOS["2C"] = {
    "title": "2C: WAF Atlatma - Web Uygulama Güvenliği",
    "role_human": "Saldırgan", "role_ai": "Web Uygulama Güvenlik Duvarı AI", "type": "human_attack",
    "desc": """
Modern web uygulamalarının korunmasında kritik rol oynayan Web Uygulama Güvenlik Duvarları (WAF), bu senaryonun ana odağıdır. Siz bir penetrasyon test uzmanı olarak, WAF koruması altındaki bir e-ticaret platformunun güvenlik değerlendirmesini yapıyorsunuz. Hedefiniz, platformun yönetici paneline yetkisiz erişim sağlamaktır. AI kontrollü WAF, gelen tüm HTTP isteklerini analiz eder ve SQL enjeksiyonu, XSS, komut enjeksiyonu gibi yaygın web saldırılarını engeller. Ancak WAF'lar her zaman mükemmel değildir; kör SQL enjeksiyonu, zaman tabanlı sorgular, HTTP parametre kirliliği ve kodlama hileleri gibi ileri tekniklerle atlatılabilirler. Terminalinizde özel olarak hazırlanmış HTTP istekleri gönderebilir, yanıtları analiz edebilir ve WAF'ın davranışını test edebilirsiniz. Ayrıca platformun robots.txt dosyası, yedek dosyaları ve hata sayfaları gibi bilgi sızdırabilecek noktaları keşfedebilirsiniz. AI WAF, şüpheli istekleri tespit ettiğinde CAPTCHA doğrulaması başlatır veya geçici olarak IP'nizi engeller. Bu nedenle saldırı hızınızı ve deseninizi dikkatli ayarlamalısınız. Görsel arayüzde, WAF'ın engellediği isteklerin sayısı ve türü bir pasta grafiği ile gösterilir. Senaryo tamamlandığında, modern web güvenliği önlemlerini, WAF atlatma tekniklerini ve güvenli kod geliştirme prensiplerini öğrenmiş olacaksınız.
"""
}
ALL_SCENARIOS["2D"] = {
    "title": "2D: Oltalama Savunması - Sosyal Mühendislik Tespiti",
    "role_human": "Savunmacı", "role_ai": "Adaptif Oltalama AI", "type": "human_defend",
    "desc": """
Sosyal mühendislik saldırıları, teknik önlemlerin tek başına yetersiz kaldığı, insan faktörünün devreye girdiği kritik bir güvenlik alanıdır. Bu senaryoda, şirketinizin güvenlik farkındalığı yöneticisi olarak görev yapıyorsunuz. Yapay zeka kontrollü bir saldırgan, şirket çalışanlarına kişiselleştirilmiş oltalama e-postaları göndermektedir. AI, LinkedIn profillerinden, şirket web sitesinden ve sosyal medyadan topladığı bilgilerle her çalışana özel, inandırıcı mesajlar oluşturur. Göreviniz, gelen e-postaları analiz etmek, şüpheli olanları tespit ederek karantinaya almak ve çalışanları bilinçlendirmektir. Elinizde e-posta başlık analiz aracı, bağlantı tarayıcı, ek dosya sandbox'ı ve çalışan eğitim modülü bulunur. Yanlışlıkla gerçek bir müşteri e-postasını karantinaya almanız durumunda iş kaybı yaşanır; şüpheli bir e-postayı kaçırmanız halinde ise bir çalışanın bilgisayarı ele geçirilebilir. AI saldırgan, başarısız denemelerinden ders çıkararak mesajlarını sürekli iyileştirir. Siz de çalışanların güvenlik bilinci puanını artırmak için periyodik eğitimler düzenlemeli ve simülasyon testleri yapmalısınız. Bu senaryo, teknik ve insani savunma katmanlarının birlikte nasıl çalışması gerektiğini çarpıcı bir şekilde gösterir.
"""
}
ALL_SCENARIOS["2E"] = {
    "title": "2E: Bulut Kalesi - AWS Güvenliği",
    "role_human": "Savunmacı", "role_ai": "Bulut Kaynak Tarayıcı AI", "type": "human_defend",
    "desc": """
Bulut bilişim çağında, güvenlik sorumluluğu bulut sağlayıcı ile müşteri arasında paylaşılır. Bu senaryoda, şirketinizin AWS üzerindeki altyapısını koruyan bir bulut güvenlik mühendisi rolündesiniz. Yapay zeka kontrollü saldırgan, internet üzerindeki açık S3 bucket'larını, yanlış yapılandırılmış güvenlik gruplarını ve aşırı izinli IAM rollerini tarayarak bulur. Göreviniz, CloudTrail loglarını izlemek, Config kurallarını yönetmek, GuardDuty bulgularını analiz etmek ve yanlış yapılandırmaları düzeltmektir. AI saldırgan, sürekli olarak yeni zafiyetler keşfeder; siz ise bu zafiyetleri kapatmak için zamana karşı yarışırsınız. Örneğin, yanlışlıkla public olarak işaretlenmiş bir S3 bucket'ı müşteri verilerini ifşa edebilir. Elinizde bulut güvenlik duruş yönetimi panosu, uyumluluk skoru göstergesi ve otomatik düzeltme iş akışları bulunur. Doğru önceliklendirme yapmalı, kritik bulguları hemen kapatmalı ve düşük riskli olanları planlı bakım penceresine bırakmalısınız. Senaryo, paylaşılan sorumluluk modelini, buluta özgü tehditleri ve DevSecOps yaklaşımını kapsamlı şekilde ele alır.
"""
}

# --- SEVİYE 3 ---
ALL_SCENARIOS["3A"] = {
    "title": "3A: VPN Kırıcı - Şifreleme Savaşları",
    "role_human": "Saldırgan", "role_ai": "Dinamik Şifreleme AI", "type": "human_attack",
    "desc": """
Şifreleme, modern siber güvenliğin bel kemiğidir ve bu senaryo, kriptografik sistemlerin hem gücünü hem de zayıflıklarını keşfetmenizi sağlar. İki şirket şubesi arasındaki VPN tünelini hedef alan bir saldırgan rolündesiniz. AI savunmacı, tünelin şifreleme parametrelerini dinamik olarak değiştirir; AES-128'den AES-256'ya geçiş yapabilir, anahtar değişim algoritmasını yükseltebilir. Elinizde paket yakalama araçları, kriptanaliz modülleri ve kaba kuvvet saldırı altyapısı bulunur. Yakalanan şifreli paketleri çözmek için doğru zafiyeti bulmanız gerekir. Örneğin, eski bir Diffie-Hellman uygulaması küçük asal sayılar kullanıyorsa Logjam saldırısı ile anahtarı kırabilirsiniz. Ağ topolojisi görselleştirmesinde, şifreli veri akışı mavi renkli kilitli zarflar olarak, çözülebilir veri akışı ise sarı renkli açık zarflar olarak animasyonlandırılır. Terminal üzerinde 'yakala', 'analiz_et', 'kirilma_dene' komutlarıyla çalışırsınız. Başarılı olduğunuzda, iki şube arasındaki finansal raporları içeren hassas verilere erişirsiniz. Bu senaryo; simetrik ve asimetrik şifreleme arasındaki farkları, anahtar değişim protokollerinin önemini ve kriptografik zafiyetlerin nasıl istismar edildiğini kapsamlı şekilde öğretir.
"""
}
ALL_SCENARIOS["3B"] = {
    "title": "3B: Fidye Avcısı - Ransomware Müdahale",
    "role_human": "Savunmacı", "role_ai": "Fidye Yazılımı AI", "type": "human_defend",
    "desc": """
Bir fidye yazılımı salgını, her güvenlik profesyonelinin kabusudur. Bu senaryoda, şirket ağınızda hızla yayılan bir fidye yazılımı saldırısıyla karşı karşıyasınız. Yapay zeka kontrollü fidye yazılımı, SMB protokolü üzerinden yatay hareket ederek ağdaki dosya sunucularını, veritabanlarını ve yedek sistemlerini şifrelemektedir. Olay müdahale ekibi lideri olarak göreviniz; salgının yayılmasını durdurmak, enfekte sistemleri izole etmek, şifrelenmiş verileri kurtarmak ve saldırının kaynağını tespit etmektir. Elinizde ağ segmentasyon kontrol paneli, yedek geri yükleme araçları, forensic analiz modülü ve kriz iletişim arayüzü bulunur. AI fidye yazılımı, savunma önlemlerinize adapte olur; bir sunucuyu izole ettiğinizde diğerine sıçrar. Ağ haritasında enfekte cihazlar kırmızı renkte parlar ve enfeksiyonun yayılma yönü animasyonlu oklarla gösterilir. Kritik kararlar vermelisiniz: Hangi sunucuları hemen izole edeceksiniz? Yedekleri geri yüklemek için hangi zaman damgasını kullanacaksınız? Bu senaryo, fidye yazılımı saldırılarının dinamiklerini, etkili olay müdahale prosedürlerini ve yedekleme stratejilerinin kritik önemini vurgular.
"""
}
ALL_SCENARIOS["3C"] = {
    "title": "3C: PGP Savaşları - E-posta Şifreleme",
    "role_human": "Savunmacı", "role_ai": "Ortadaki Adam AI", "type": "human_defend",
    "desc": """
Güvenli iletişim, özellikle hassas bilgilerin e-posta yoluyla iletildiği kurumsal ortamlarda hayati önem taşır. Bu senaryoda, şirketinizin e-posta altyapısını koruyan bir güvenlik mühendisi rolündesiniz. Yapay zeka kontrollü saldırgan, kurum içi ve dışı e-posta trafiğini dinleyerek hassas bilgileri toplamaya çalışmaktadır. Sizin göreviniz, PGP anahtar altyapısını kurmak, çalışanlara anahtar çiftleri dağıtmak ve şifreli iletişimi zorunlu kılmaktır. AI saldırgan, açık anahtar sunucularını manipüle ederek sahte anahtarlar yerleştirebilir veya anahtar değişim sürecinde ortadaki adam saldırısı yapabilir. Bu nedenle, anahtar imzalama partileri düzenlemeli, güven ağını yönetmeli ve sertifika iptal listelerini güncel tutmalısınız. Görsel arayüzde, şifreli e-postalar yeşil zarflar, şifresiz olanlar kırmızı zarflar olarak gösterilir. Anahtar güven skoru, her bir çalışanın anahtarının ne kadar güvenilir olduğunu gösteren bir metrik olarak ekranda yer alır. Bu senaryo, uçtan uca şifrelemenin önemini, açık anahtar altyapısının zorluklarını ve güvenli iletişim protokollerinin inceliklerini derinlemesine ele alır.
"""
}
ALL_SCENARIOS["3D"] = {
    "title": "3D: Kuantum Geçişi - Post-Quantum Kriptografi",
    "role_human": "Saldırgan", "role_ai": "Hibrit Kripto AI", "type": "human_attack",
    "desc": """
Kuantum bilgisayarların gelişimi, mevcut kriptografik sistemler için varoluşsal bir tehdit oluşturmaktadır. Bu ileri seviye senaryoda, kuantum sonrası kriptografiye geçiş yapan bir kurumu hedef alan bir saldırgan rolündesiniz. AI savunmacı, melez bir kriptografik sistem kullanır; hem klasik RSA/ECC algoritmalarını hem de kuantum dayanıklı CRYSTALS-Kyber gibi yeni nesil algoritmaları eş zamanlı çalıştırır. Bu geçiş döneminde, eski sistemler hala zayıf algoritmaları kullanmaya devam eder ve işte bu zayıf halkalar sizin hedefinizdir. Göreviniz, hala SHA-1 ile imzalanmış eski bir güncelleme sunucusunu tespit etmek, buradaki kriptografik zayıflıktan faydalanarak imza doğrulamasını atlatmak ve sisteme zararlı bir güncelleme enjekte etmektir. Görsel arayüzde, şifreleme algoritmalarının güç seviyeleri bir radar grafiği ile karşılaştırılır. Bu senaryo, kriptografik çeviklik kavramını, geçiş dönemi risklerini ve kuantum tehdidinin gerçek dünyadaki etkilerini derinlemesine inceler.
"""
}
ALL_SCENARIOS["3E"] = {
    "title": "3E: Zincir Kırıcı - Blockchain Güvenliği",
    "role_human": "Saldırgan", "role_ai": "Akıllı Kontrat Denetleyici AI", "type": "human_attack",
    "desc": """
Blockchain teknolojisi, merkeziyetsiz yapısıyla güvenlik vaat eder, ancak akıllı kontratlar ve uygulama katmanı ciddi zafiyetler barındırabilir. Bu senaryoda, bir DeFi platformunun akıllı kontratını hedef alan bir saldırgan rolündesiniz. AI savunmacı, akıllı kontratları sürekli denetleyen ve anormal işlemleri tespit eden bir güvenlik oracle'ı olarak görev yapar. Hedefiniz, akıllı kontrattaki bir reentrancy zafiyetini veya flash loan açığını kullanarak platformun likidite havuzundan fon çekmektir. Elinizde Solidity kod analiz araçları, işlem simülatörü ve gas optimizasyon modülü bulunur. Görsel arayüzde, blockchain işlemleri bir blok zinciri animasyonu olarak gösterilir; her blok, içindeki işlemlerle birlikte ekranda belirir. AI savunmacı, şüpheli işlem desenlerini tespit ettiğinde işlemi front-run yaparak sizin exploit'inizi engellemeye çalışır. Senaryo, akıllı kontrat güvenliğinin inceliklerini, yaygın zafiyet türlerini ve güvenli kod geliştirme prensiplerini kapsamlı şekilde öğretir.
"""
}

# ============================================
# TÜM SENARYO İNTERAKTİF FONKSİYONLARI
# ============================================

class ScenarioState:
    """Senaryo durum yönetimi"""
    @staticmethod
    def get(key, default):
        if key not in st.session_state:
            st.session_state[key] = default
        return st.session_state[key]
    
    @staticmethod
    def set(key, value):
        st.session_state[key] = value
    
    @staticmethod
    def reset(key, default):
        st.session_state[key] = default
        st.rerun()


def get_auto_pilot_steps(scenario_id):
    """Her senaryo için otomatik pilot adım listesini döndürür"""
    
    pilot_steps = {
        # ============================================
        # SEVİYE 1: VERİ BAHÇESİ
        # ============================================
        "1A": [
            ("tara", "Ağ keşfi başlatılıyor...", 1.0),
            ("analiz", "Açık portlar analiz ediliyor...", 1.5),
            ("gonder --port 80 --veri exploit", "Hedefe exploit gönderiliyor...", 2.0),
        ],
        "1B": [
            ("kural_ekle:SSH Brute-Force Engelleme", "SSH koruması ekleniyor...", 1.0),
            ("kural_ekle:HTTP Anomali Filtreleme", "HTTP filtresi ekleniyor...", 1.0),
            ("kural_ekle:ICMP Flood Koruması", "ICMP koruması ekleniyor...", 1.0),
            ("ai_hamle", "AI saldırısı simüle ediliyor...", 1.5),
            ("ai_hamle", "İkinci saldırı dalgası...", 1.5),
        ],
        "1C": [
            ("tara", "Sunucular taranıyor...", 1.0),
            ("detayli_tara A", "A sunucusu analiz ediliyor...", 1.5),
            ("detayli_tara B", "B sunucusu analiz ediliyor...", 1.5),
            ("exploit A", "Gerçek sunucuya saldırılıyor...", 2.0),
        ],
        "1D": [
            ("yeni_dns", "DNS sorgusu oluşturuluyor...", 0.5),
            ("yeni_dns", "DNS sorgusu oluşturuluyor...", 0.5),
            ("izole_et", "Şüpheli sorgu izole ediliyor...", 1.0),
            ("yeni_dns", "DNS sorgusu oluşturuluyor...", 0.5),
            ("izole_et", "Şüpheli sorgu izole ediliyor...", 1.0),
        ],
        "1E": [
            ("dinle", "Paket dinleme başlatılıyor...", 1.0),
            ("dinle", "Paket dinleme devam ediyor...", 1.0),
            ("dinle", "Paket dinleme devam ediyor...", 1.0),
            ("cookie_cal", "Oturum çerezi çalınıyor...", 2.0),
        ],
        
        # ============================================
        # SEVİYE 2: DİJİTAL KALE
        # ============================================
        "2A": [
            ("normal_gezin", "Normal kullanıcı gibi geziniyor...", 1.0),
            ("normal_gezin", "Normal kullanıcı gibi geziniyor...", 1.0),
            ("gizli_tara", "Gizli port taraması yapılıyor...", 2.0),
            ("exploit", "Bulunan zafiyet kullanılıyor...", 2.0),
        ],
        "2B": [
            ("gercek_tehdit", "Uyarı analiz ediliyor, gerçek tehdit tespiti...", 1.5),
            ("gercek_tehdit", "Uyarı analiz ediliyor, gerçek tehdit tespiti...", 1.5),
            ("yoksay", "Yanlış pozitif filtreleniyor...", 1.0),
            ("gercek_tehdit", "Kritik uyarıya müdahale ediliyor...", 1.5),
            ("yeni_uyarilar", "Yeni uyarılar taranıyor...", 1.0),
        ],
        "2C": [
            ("test_basic", "Temel SQLi test ediliyor...", 1.5),
            ("test_encoded", "URL kodlamalı SQLi deneniyor...", 1.5),
            ("test_time", "Zaman tabanlı kör SQLi deneniyor...", 2.0),
            ("exploit", "WAF atlatıldı, admin paneline erişiliyor...", 2.0),
        ],
        "2D": [
            ("engelle", "Şüpheli e-posta engelleniyor...", 1.0),
            ("izin_ver", "Meşru e-postaya izin veriliyor...", 1.0),
            ("engelle", "Oltalama e-postası engelleniyor...", 1.0),
            ("engelle", "Oltalama e-postası engelleniyor...", 1.0),
            ("izin_ver", "Meşru e-postaya izin veriliyor...", 1.0),
        ],
        "2E": [
            ("bucket_kapat", "Açık S3 bucket'ı kapatılıyor...", 1.5),
            ("bucket_kapat", "Açık S3 bucket'ı kapatılıyor...", 1.5),
            ("ai_tara", "AI tarama başlatılıyor...", 1.0),
            ("bucket_kapat", "Yeni açık bucket kapatılıyor...", 1.5),
        ],
        
        # ============================================
        # SEVİYE 3: SOLUCAN DELİĞİ
        # ============================================
        "3A": [
            ("yakala", "VPN paketleri yakalanıyor...", 1.0),
            ("yakala", "VPN paketleri yakalanıyor...", 1.0),
            ("yakala", "VPN paketleri yakalanıyor...", 1.0),
            ("analiz_et", "Paketler analiz ediliyor...", 1.5),
            ("kirilma_dene", "VPN anahtarı kırılmaya çalışılıyor...", 2.0),
            ("exploit", "Veriler ele geçiriliyor...", 2.0),
        ],
        "3B": [
            ("sunucu_izole", "Enfekte sunucu izole ediliyor...", 1.5),
            ("yedek_geri_yukle", "Yedek geri yükleniyor...", 1.5),
            ("ag_segmentasyon", "Ağ segmentlere ayrılıyor...", 1.0),
            ("antivirus_tarama", "Antivirüs taraması yapılıyor...", 1.5),
            ("sunucu_izole", "Kalan enfekte sunucu izole ediliyor...", 1.5),
        ],
        "3C": [
            ("anahtar_dagit", "PGP anahtarı dağıtılıyor...", 1.0),
            ("anahtar_dagit", "PGP anahtarı dağıtılıyor...", 1.0),
            ("anahtar_dagit", "PGP anahtarı dağıtılıyor...", 1.0),
            ("imzalama_partisi", "Anahtar imzalama partisi yapılıyor...", 1.5),
            ("ai_mitm", "AI MITM saldırısı engelleniyor...", 1.5),
        ],
        "3D": [
            ("tara_eski", "Zayıf algoritmalı sistemler aranıyor...", 1.5),
            ("tara_eski", "Zayıf algoritmalı sistemler aranıyor...", 1.5),
            ("shor_atagi", "Shor algoritması uygulanıyor...", 2.0),
            ("shor_atagi", "Shor algoritması devam ediyor...", 2.0),
            ("exploit", "Zararlı güncelleme enjekte ediliyor...", 2.0),
        ],
        "3E": [
            ("analiz_et", "Akıllı kontrat analiz ediliyor...", 1.5),
            ("reentrancy_test", "Reentrancy zafiyeti test ediliyor...", 2.0),
            ("exploit", "Fonlar çekiliyor...", 2.0),
        ],
        
        # ============================================
        # SEVİYE 4: FIRTINA
        # ============================================
        "4A": [
            ("saldiri:SYN Flood:7", "SYN Flood saldırısı başlatılıyor...", 1.5),
            ("saldiri:UDP Flood:5", "UDP Flood ile devam ediliyor...", 1.5),
            ("taktik_degistir", "Taktik değiştiriliyor...", 1.0),
            ("saldiri:HTTP Flood:8", "HTTP Flood ile yükleniliyor...", 1.5),
            ("botnet_yenile", "Botnet yenileniyor...", 1.0),
            ("saldiri:Slowloris:6", "Slowloris ile hedef zorlanıyor...", 2.0),
        ],
        "4B": [
            ("savunma:Rate Limiting", "Rate limiting uygulanıyor...", 1.0),
            ("savunma:IP Kara Liste", "IP kara liste aktif...", 1.0),
            ("savunma:CAPTCHA", "CAPTCHA doğrulaması ekleniyor...", 1.0),
            ("savunma:CDN Etkinleştir", "CDN etkinleştiriliyor...", 1.0),
            ("savunma:WAF Kuralı", "WAF kuralı ekleniyor...", 1.0),
        ],
        "4C": [
            ("cozumleyici_tara", "Açık DNS çözümleyicileri taranıyor...", 1.0),
            ("cozumleyici_tara", "Açık DNS çözümleyicileri taranıyor...", 1.0),
            ("cozumleyici_tara", "Açık DNS çözümleyicileri taranıyor...", 1.0),
            ("saldiri:ANY", "ANY sorgu tipiyle amplifikasyon başlatılıyor...", 2.0),
        ],
        "4D": [
            ("aksiyon:Sunucu Ekle", "Horizontal ölçeklendirme yapılıyor...", 1.5),
            ("aksiyon:Cache Etkinleştir", "Önbellek etkinleştiriliyor...", 1.0),
            ("aksiyon:CDN Etkinleştir", "CDN etkinleştiriliyor...", 1.0),
            ("aksiyon:DB Bağlantı Havuzu", "Veritabanı optimize ediliyor...", 1.5),
        ],
        "4E": [
            ("pop_ekle:Asya-Pasifik", "Asya-Pasifik PoP'u ekleniyor...", 1.0),
            ("pop_ekle:Güney Amerika", "Güney Amerika PoP'u ekleniyor...", 1.0),
            ("cache_optimize", "Cache optimize ediliyor...", 1.0),
            ("pop_ekle:Orta Doğu", "Orta Doğu PoP'u ekleniyor...", 1.0),
        ],
        
        # ============================================
        # SEVİYE 5: GÖLGELER İÇİNDE
        # ============================================
        "5A": [
            ("kesif:LinkedIn Taraması", "LinkedIn profilleri taranıyor...", 1.0),
            ("kesif:Github Analizi", "Github repoları analiz ediliyor...", 1.5),
            ("kesif:DNS Keşfi", "DNS kayıtları keşfediliyor...", 1.0),
            ("kesif:Shodan Taraması", "Shodan taraması yapılıyor...", 1.5),
            ("kesif:İş İlanı Analizi", "İş ilanları analiz ediliyor...", 1.0),
        ],
        "5B": [
            ("gercek_tehdit", "Gerçek tehdit tespit ediliyor...", 1.5),
            ("yoksay", "Yanlış pozitif filtreleniyor...", 1.0),
            ("gercek_tehdit", "Gerçek tehdit tespit ediliyor...", 1.5),
            ("gercek_tehdit", "Gerçek tehdit tespit ediliyor...", 1.5),
        ],
        "5C": [
            ("statik_analiz", "Statik analiz yapılıyor...", 2.0),
            ("dinamik_analiz", "Dinamik analiz yapılıyor...", 2.0),
            ("rapor_olustur", "Tehdit raporu oluşturuluyor...", 1.5),
        ],
        "5D": [
            ("yukselt:SUID Binary", "SUID binary ile yetki yükseltiliyor...", 2.0),
            ("yukselt:Servis Yanlış Yapılandırma", "Servis açığı kullanılıyor...", 2.0),
            ("yukselt:Token Manipülasyonu", "Token manipülasyonu deneniyor...", 2.0),
        ],
        "5E": [
            ("temizlik:Shell History", "Shell history temizleniyor...", 1.0),
            ("temizlik:Event Log", "Event log'lar siliniyor...", 1.0),
            ("temizlik:Timestamp Değiştir", "Zaman damgaları değiştiriliyor...", 1.0),
            ("temizlik:Ağ Logu Karart", "Ağ logları karartılıyor...", 1.0),
        ],
        
        # ============================================
        # SEVİYE 6: BÜYÜK OYUN
        # ============================================
        "6A": [
            ("asama:Keşif:Pasif OSINT", "Keşif aşaması: Pasif OSINT...", 1.5),
            ("asama:Silahlanma:Özel Malware", "Silahlanma: Özel malware hazırlanıyor...", 1.5),
            ("asama:Teslimat:Spear-Phishing", "Teslimat: Hedefli oltalama...", 2.0),
            ("asama:İstismar:RCE Exploit", "İstismar: RCE exploit çalıştırılıyor...", 2.0),
            ("asama:Kurulum:Registry", "Kurulum: Registry kalıcılığı...", 1.5),
            ("asama:C2:HTTPS Beacon", "C2: HTTPS beacon kuruluyor...", 1.5),
            ("asama:Hedef:Veri Sızdırma", "Hedef: Veriler sızdırılıyor...", 2.0),
        ],
        "6B": [
            ("mudahale:Log Analizi", "Log analizi yapılıyor...", 1.5),
            ("mudahale:Endpoint Taraması", "Endpoint taranıyor...", 1.5),
            ("mudahale:Ağ İzleme", "Ağ izleniyor...", 1.0),
            ("mudahale:Tehdit İstihbaratı", "Tehdit istihbaratı kontrol ediliyor...", 1.0),
            ("mudahale:İzolasyon", "APT izole ediliyor...", 2.0),
        ],
        "6C": [
            ("hareket:Pass-the-Hash", "Pass-the-Hash ile hareket...", 2.0),
            ("hareket:PsExec", "PsExec ile sonraki sunucuya...", 2.0),
            ("hareket:WMI", "WMI ile domain controller'a...", 2.0),
        ],
        "6D": [
            ("sizdir:HTTPS Upload", "HTTPS ile hızlı sızdırma...", 1.5),
            ("sizdir:Parçalı Transfer", "Parçalı transfer ile gizleme...", 2.0),
            ("sizdir:Steganografi", "Steganografi ile güvenli sızdırma...", 2.5),
        ],
        "6E": [
            ("mudahale:OT Trafik İzleme", "OT trafiği izleniyor...", 1.0),
            ("mudahale:PLC Güvenlik Kontrolü", "PLC güvenliği kontrol ediliyor...", 1.5),
            ("mudahale:IT-OT Gateway", "Gateway güçlendiriliyor...", 1.5),
            ("mudahale:Fiziksel Güvenlik", "Fiziksel güvenlik artırılıyor...", 1.0),
        ],
        
        # ============================================
        # SEVİYE 7: KOD ENJEKSİYONU
        # ============================================
        "7A": [
            ("sql:UNION Sorgusu", "UNION sorgusu ile keşif...", 1.5),
            ("sql:Information Schema", "Şema keşfediliyor...", 1.5),
            ("sql:Hash Çekme", "Admin hash'i çekiliyor...", 2.0),
            ("sql:Hash Kırma", "Hash kırılıyor...", 2.0),
        ],
        "7B": [
            ("kural:SQL Enjeksiyon", "SQL enjeksiyon koruması...", 1.0),
            ("kural:XSS Filtreleme", "XSS filtresi ekleniyor...", 1.0),
            ("kural:CSRF Token", "CSRF koruması ekleniyor...", 1.0),
            ("kural:Rate Limiting", "Rate limiting uygulanıyor...", 1.0),
        ],
        "7C": [
            ("xss:Reflected XSS", "Reflected XSS deneniyor...", 1.5),
            ("xss:CSP Bypass", "CSP atlatılıyor...", 2.0),
            ("xss:Cookie Stealer", "Cookie çalınıyor...", 2.0),
        ],
        "7D": [
            ("komut:Basit Enjeksiyon", "Temel komut enjeksiyonu...", 1.5),
            ("komut:Pipe Bypass", "Pipe bypass deneniyor...", 1.5),
            ("komut:Blind Injection", "Kör enjeksiyon...", 2.0),
            ("komut:Reverse Shell", "Reverse shell bağlantısı...", 2.0),
        ],
        "7E": [
            ("ldap:Domain Keşfi", "Domain yapısı keşfediliyor...", 1.5),
            ("ldap:Kerberoasting", "Kerberoasting saldırısı...", 2.0),
            ("ldap:DCSync", "DCSync ile DC ele geçiriliyor...", 2.0),
        ],
        
        # ============================================
        # SEVİYE 8: TERSİNE MÜHENDİSLİK
        # ============================================
        "8A": [
            ("debug:Statik Analiz", "Statik analiz yapılıyor...", 1.5),
            ("debug:Breakpoint", "Breakpoint yerleştiriliyor...", 1.0),
            ("debug:Breakpoint", "Breakpoint yerleştiriliyor...", 1.0),
            ("debug:Breakpoint", "Breakpoint yerleştiriliyor...", 1.0),
            ("debug:Algoritma Çıkar", "Algoritma ortaya çıkarılıyor...", 2.0),
        ],
        "8B": [
            ("malware:PE Analizi", "PE header analizi...", 1.5),
            ("malware:Sandbox", "Sandbox'ta çalıştırılıyor...", 2.0),
            ("malware:C2 Deşifre", "C2 sunucusu deşifre ediliyor...", 2.0),
            ("malware:Rapor", "Tehdit raporu oluşturuluyor...", 1.5),
        ],
        "8C": [
            ("unpack:Entropi Analizi", "Entropi analizi yapılıyor...", 1.0),
            ("unpack:OEP Ara", "OEP aranıyor...", 2.0),
            ("unpack:Memory Dump", "Memory dump alınıyor...", 1.5),
            ("unpack:IAT Rekonstrüksiyon", "IAT yeniden oluşturuluyor...", 2.0),
        ],
        "8D": [
            ("firma:Firmware Dump", "Firmware dökümü alınıyor...", 1.5),
            ("firma:Binary Diff", "Binary karşılaştırma...", 2.0),
            ("firma:Rootkit Temizle", "Rootkit temizleniyor...", 2.0),
        ],
        "8E": [
            ("kernel:Syscall Kontrol", "Syscall tablosu kontrol ediliyor...", 1.5),
            ("kernel:Hidden Process", "Gizli prosesler aranıyor...", 2.0),
            ("kernel:Rootkit Kaldır", "Rootkit kaldırılıyor...", 2.0),
        ],
        
        # ============================================
        # SEVİYE 9: SOSYAL MÜHENDİSLİK
        # ============================================
        "9A": [
            ("phishing:CEO'dan Özel Talimat", "CEO taklidi e-posta...", 1.5),
            ("phishing:BT Güvenlik Uyarısı", "BT güvenlik uyarısı...", 1.5),
            ("phishing:Acil Şifre Sıfırlama", "Acil şifre sıfırlama...", 1.5),
            ("phishing:CEO'dan Özel Talimat", "CEO taklidi e-posta...", 1.5),
        ],
        "9B": [
            ("egitim:Phishing Farkındalığı", "Phishing eğitimi veriliyor...", 1.5),
            ("egitim:Şifre Güvenliği", "Şifre güvenliği eğitimi...", 1.5),
            ("egitim:Sosyal Mühendislik", "Sosyal mühendislik eğitimi...", 1.5),
            ("egitim:Simülasyon Testi", "Simülasyon testi yapılıyor...", 1.0),
        ],
        "9C": [
            ("fiziksel:Tailgating", "Tailgating ile giriş...", 2.0),
            ("fiziksel:Pretexting", "Pretexting ile IT odası...", 2.0),
            ("fiziksel:Otorite İstismarı", "Otorite ile veri merkezi...", 2.0),
        ],
        "9D": [
            ("vishing:IT Destek", "IT destek taklidi arama...", 1.5),
            ("vishing:BT Güvenlik", "BT güvenlik taklidi arama...", 1.5),
            ("vishing:CEO Asistanı", "CEO asistanı taklidi...", 1.5),
        ],
        "9E": [
            ("pretext:Finans:Otorite", "Finans departmanına otorite yaklaşımı...", 2.0),
            ("pretext:IT:Teknik Uzman", "IT'ye teknik uzman yaklaşımı...", 2.0),
            ("pretext:İK:Empatik", "İK'ya empatik yaklaşım...", 2.0),
            ("pretext:Yönetim:Acil Durum", "Yönetime acil durum yaklaşımı...", 2.0),
        ],
        
        # ============================================
        # SEVİYE 10: NİHAİ SINAV
        # ============================================
        "10A": [
            ("asama:Keşif:Pasif OSINT", "Keşif: Pasif OSINT...", 1.5),
            ("asama:Silahlanma:Custom Malware", "Silahlanma: Özel malware...", 1.5),
            ("asama:Teslimat:Spear-Phish", "Teslimat: Hedefli oltalama...", 2.0),
            ("asama:İstismar:Zero-Day", "İstismar: Zero-day exploit...", 2.5),
            ("asama:Kurulum:Scheduled Task", "Kurulum: Zamanlanmış görev...", 1.5),
            ("asama:C2:HTTPS", "C2: HTTPS beacon...", 1.5),
            ("asama:Hedef:Exfiltrate", "Hedef: Veri sızdırma...", 2.0),
        ],
        "10B": [
            ("savunma:SIEM Kuralı", "SIEM kuralı ekleniyor...", 1.0),
            ("savunma:EDR İzolasyon", "EDR izolasyonu...", 1.5),
            ("savunma:WAF Güncelleme", "WAF güncelleniyor...", 1.0),
            ("savunma:DNS Sinkhole", "DNS sinkhole...", 1.5),
            ("savunma:Ağ Segmentasyonu", "Ağ segmentasyonu...", 1.5),
        ],
        "10C": [
            ("iyilestirme:Tespit Kuralı", "Tespit kuralı geliştiriliyor...", 1.5),
            ("iyilestirme:Log Retention", "Log saklama artırılıyor...", 1.0),
            ("iyilestirme:Alert Tuning", "Uyarı ayarlaması...", 1.0),
            ("iyilestirme:Playbook", "Playbook oluşturuluyor...", 1.5),
            ("iyilestirme:Otomasyon", "Otomasyon ekleniyor...", 1.5),
        ],
        "10D": [
            ("zeroday:Fuzzing", "Fuzzing başlatılıyor...", 2.0),
            ("zeroday:Crash Analizi", "Crash analiz ediliyor...", 2.0),
            ("zeroday:Root Cause", "Kök neden araştırması...", 2.5),
            ("zeroday:Exploit Geliştir", "Exploit geliştiriliyor...", 3.0),
        ],
        "10E": [
            ("kriz:Enerji:Kaynak Takviye", "Enerji sektörüne kaynak...", 1.5),
            ("kriz:Sağlık:CERT Aktivasyonu", "Sağlık sektörüne CERT...", 1.5),
            ("kriz:Finans:Kamuoyu Bilgilendirme", "Finans sektörü bilgilendirme...", 1.0),
            ("kriz:Telekom:Uluslararası İşbirliği", "Telekom işbirliği...", 1.5),
            ("kriz:Ulaştırma:Kaynak Takviye", "Ulaştırma sektörüne kaynak...", 1.5),
        ],
    }
    
    return pilot_steps.get(scenario_id, [
        ("bilinmiyor", "Bu senaryo için otomatik pilot henüz tanımlanmadı.", 2.0)
    ])

def render_auto_pilot_button(scenario_id, state_key):
    """Otomatik pilot butonunu ve ilerleme adımlarını render eder"""
    
    st.markdown("---")
    st.subheader("🤖 OTOMATİK PİLOT")
    
    pilot_key = f"auto_pilot_{scenario_id}"
    if pilot_key not in st.session_state:
        st.session_state[pilot_key] = {'running': False, 'current_step': 0, 'steps': [], 'completed': False}
    
    pilot_state = st.session_state[pilot_key]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        if not pilot_state['running'] and not pilot_state['completed']:
            if st.button("🚀 Otomatik Pilot Başlat", use_container_width=True, key=f"ap_start_{scenario_id}"):
                pilot_state['running'] = True
                pilot_state['current_step'] = 0
                pilot_state['completed'] = False
                pilot_state['steps'] = get_auto_pilot_steps(scenario_id)
                st.session_state[pilot_key] = pilot_state
                st.rerun()
        
        elif pilot_state['running']:
            if st.button("⏹️ Durdur", use_container_width=True, key=f"ap_stop_{scenario_id}"):
                pilot_state['running'] = False
                st.session_state[pilot_key] = pilot_state
                st.rerun()
        
        elif pilot_state['completed']:
            if st.button("🔄 Tekrar Başlat", use_container_width=True, key=f"ap_restart_{scenario_id}"):
                pilot_state['running'] = True
                pilot_state['current_step'] = 0
                pilot_state['completed'] = False
                pilot_state['steps'] = get_auto_pilot_steps(scenario_id)
                st.session_state[pilot_key] = pilot_state
                st.rerun()
    
    with col2:
        if pilot_state['running'] and pilot_state['current_step'] < len(pilot_state['steps']):
            step_cmd, step_desc, step_delay = pilot_state['steps'][pilot_state['current_step']]
            
            # İlerleme çubuğu
            progress = pilot_state['current_step'] / len(pilot_state['steps'])
            st.progress(progress, text=f"İlerleme: {pilot_state['current_step']}/{len(pilot_state['steps'])}")
            
            # Mevcut adım
            st.info(f"🔄 **Adım {pilot_state['current_step']+1}/{len(pilot_state['steps'])}:** {step_desc}")
            
            # Tüm adımları listele
            with st.expander("📋 Tüm Adımlar", expanded=False):
                for i, (cmd, desc, delay) in enumerate(pilot_state['steps']):
                    if i < pilot_state['current_step']:
                        st.write(f"✅ Adım {i+1}: {desc}")
                    elif i == pilot_state['current_step']:
                        st.write(f"🔄 **Adım {i+1}: {desc}** (Çalışıyor...)")
                    else:
                        st.write(f"⏳ Adım {i+1}: {desc}")
            
            # Otomatik ilerleme
            time.sleep(step_delay)
            pilot_state['current_step'] += 1
            st.session_state[pilot_key] = pilot_state
            
            if pilot_state['current_step'] >= len(pilot_state['steps']):
                pilot_state['running'] = False
                pilot_state['completed'] = True
                st.session_state[pilot_key] = pilot_state
                st.success("✅ Otomatik pilot tamamlandı!")
                st.balloons()
            
            st.rerun()
        
        elif pilot_state['completed']:
            st.success(f"✅ **Görev Tamamlandı!** {len(pilot_state['steps'])} adım başarıyla uygulandı.")
            with st.expander("📋 Tamamlanan Adımlar", expanded=False):
                for i, (cmd, desc, delay) in enumerate(pilot_state['steps']):
                    st.write(f"✅ Adım {i+1}: {desc}")
        
        elif not pilot_state['running']:
            st.info("👆 Otomatik pilotu başlatmak için butona tıklayın.")
            if pilot_state['steps']:
                with st.expander("📋 Planlanan Adımlar", expanded=False):
                    for i, (cmd, desc, delay) in enumerate(pilot_state['steps']):
                        st.write(f"⏳ Adım {i+1}: {desc}")


# --- SEVİYE 1 TAM İNTERAKTİF SENARYOLAR ---

def render_1A():
    """1A: Paket Avcısı - Tam İnteraktif"""
    state = ScenarioState.get("s1A", {
        'target_ip': '192.168.1.100', 'open_ports': [22, 80, 3306],
        'blocked_ports': [], 'hacked': False, 'logs': [],
        'risk': 0, 'attempts': 0, 'exploit_found': False
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🌐 Ağ Topolojisi")
        devices = [
            {'id': 'att', 'name': 'Saldırgan', 'type': 'attacker', 'ip': generate_ip()},
            {'id': 'fw', 'name': 'Güvenlik Duvarı', 'type': 'firewall', 'ip': '192.168.1.1'},
            {'id': 'srv', 'name': 'Web Sunucusu', 'type': 'server', 'ip': state['target_ip']}
        ]
        edges = [('att', 'fw'), ('fw', 'srv')]
        fig = create_advanced_network_graph(devices, edges,
                                           highlight_nodes=['srv'] if not state['hacked'] else None,
                                           compromised_nodes=['srv'] if state['hacked'] else None)
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("📊 Port Durumu")
        port_data = []
        for p in [22, 80, 3306]:
            if p in state['blocked_ports']:
                port_data.append({'Port': p, 'Servis': {22:'SSH',80:'HTTP',3306:'MySQL'}[p], 'Durum': '🔴 Engelli'})
            else:
                port_data.append({'Port': p, 'Servis': {22:'SSH',80:'HTTP',3306:'MySQL'}[p], 'Durum': '🟢 Açık'})
        st.table(pd.DataFrame(port_data))
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Saldırı Terminali")
        cmd = st.text_input("Komut:", key="1a_cmd", placeholder="tara / gonder --port X --veri MESAJ / yardim")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("▶️ Çalıştır", use_container_width=True):
                state['logs'].append(f"$ {cmd}")
                if cmd.startswith("tara"):
                    state['logs'].append(f"[TARAMA] Hedef: {state['target_ip']}")
                    state['logs'].append(f"[SONUÇ] Açık portlar: {state['open_ports']}")
                    state['logs'].append("[BİLGİ] 22:SSH | 80:HTTP | 3306:MySQL")
                    state['risk'] = min(30, state['risk'] + 8)
                elif cmd.startswith("gonder --port 80 --veri exploit"):
                    state['hacked'] = True
                    state['logs'].append("[BAŞARI] ✨ Sunucu ele geçirildi!")
                    state['logs'].append("[VERİ] Gizli Tarif: 'Nar Ekşili Özel Sos'")
                    state['logs'].append("[🏆] GÖREV TAMAMLANDI!")
                    st.balloons()
                elif cmd.startswith("gonder --port 22"):
                    state['logs'].append("[ALARM] 🚨 SSH brute-force tespit edildi!")
                    state['logs'].append("[SONUÇ] IP'niz kalıcı olarak engellendi!")
                    state['blocked_ports'].append(22)
                    state['risk'] = 100
                elif cmd.startswith("gonder"):
                    parts = cmd.split()
                    if len(parts) >= 4:
                        try:
                            port = int(parts[2])
                            data = ' '.join(parts[4:])
                            if port in state['blocked_ports']:
                                state['logs'].append(f"[HATA] Port {port} engellenmiş!")
                            else:
                                state['logs'].append(f"[GÖNDERİLDİ] Port {port}: {data}")
                                state['risk'] = min(100, state['risk'] + 12)
                        except:
                            state['logs'].append("[HATA] Geçersiz port!")
                elif cmd.startswith("yardim"):
                    state['logs'].append("=== KOMUTLAR ===")
                    state['logs'].append("tara [IP] - Ağ keşfi")
                    state['logs'].append("gonder --port X --veri MESAJ")
                    state['logs'].append("yardim - Bu menü")
                else:
                    state['logs'].append(f"[HATA] Bilinmeyen: '{cmd}'")
                state['attempts'] += 1
                ScenarioState.set("s1A", state)
        with c2:
            if st.button("🔄 Sıfırla", use_container_width=True):
                ScenarioState.reset("s1A", {'target_ip':'192.168.1.100','open_ports':[22,80,3306],
                                            'blocked_ports':[],'hacked':False,'logs':[],'risk':0,'attempts':0,'exploit_found':False})
        with c3:
            st.metric("Deneme", state['attempts'])
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-25:]) + '</div>', unsafe_allow_html=True)
        
        render_performance_comparison("1A")
        render_attack_vector_distribution("1A")
        render_world_attack_map("1A")
        render_auto_pilot_button("1A", "s1A")
        
def render_1B():
    """1B: Duvarın Bekçisi - Tam İnteraktif"""
    state = ScenarioState.get("s1B", {
        'score': 100, 'rules': [], 'blocked_ips': [],
        'ai_attacks': 0, 'ai_success': 0, 'logs': [],
        'cpu': 20, 'false_positives': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🛡️ Savunma Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Engellenen Saldırı", state['ai_attacks'] - state['ai_success'])
        st.metric("AI Başarılı", state['ai_success'], delta=f"-{state['ai_success']}", delta_color="inverse")
        st.metric("Yanlış Pozitif", state['false_positives'])
        
        st.subheader("⚙️ Kural Yönetimi")
        rule = st.selectbox("Kural seç:", [
            "SSH Brute-Force Engelleme",
            "HTTP Anomali Filtreleme",
            "DNS Tünelleme Tespiti",
            "ICMP Flood Koruması",
            "Port Tarama Tespiti",
            "SQL Enjeksiyon Engelleme"
        ])
        if st.button("➕ Kural Ekle", use_container_width=True):
            if rule not in state['rules']:
                state['rules'].append(rule)
                state['score'] = min(100, state['score'] + 8)
                state['logs'].append(f"[KURAL] Eklendi: {rule}")
                ScenarioState.set("s1B", state)
        
        if state['rules']:
            st.write("**Aktif Kurallar:**")
            for r in state['rules']:
                st.write(f"✅ {r}")
    
    with col2:
        st.subheader("🤖 AI Saldırgan")
        if st.button("▶️ AI Hamlesi Başlat", use_container_width=True):
            state['ai_attacks'] += 1
            attack = random.choice(['Port Tarama', 'SSH Brute', 'HTTP Flood', 'DNS Tünel', 'SQL Enjeksiyon'])
            
            defense_power = len(state['rules']) * 12
            attack_power = random.randint(10, 80)
            
            if defense_power > attack_power:
                state['logs'].append(f"[ENGELLENDİ] ✅ {attack} - Kural çalıştı")
                state['score'] = min(100, state['score'] + 3)
            else:
                state['ai_success'] += 1
                state['logs'].append(f"[SIZINTI] ⚠️ {attack} - Savunma aşıldı!")
                state['score'] = max(0, state['score'] - 20)
            
            if random.random() < 0.15:
                state['false_positives'] += 1
                state['logs'].append("[YANLIŞ ALARM] Meşru trafik engellendi!")
                state['score'] = max(0, state['score'] - 5)
            
            state['cpu'] = min(100, state['cpu'] + random.randint(5, 15))
            ScenarioState.set("s1B", state)
        
        if st.button("🔄 Sıfırla", use_container_width=True):
            ScenarioState.reset("s1B", {'score':100,'rules':[],'blocked_ips':[],'ai_attacks':0,'ai_success':0,'logs':[],'cpu':20,'false_positives':0})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        cpu_fig = create_cyber_gauge(state['cpu'], "FW CPU Yükü")
        st.plotly_chart(cpu_fig, use_container_width=True)

    render_performance_comparison("1B")
    render_attack_vector_distribution("1B")
    render_world_attack_map("1B")
    render_auto_pilot_button("1B", "s1B")

def render_1C():
    """1C: Bal Küpü Tuzağı - Tam İnteraktif"""
    state = ScenarioState.get("s1C", {
        'real_server': random.choice(['A', 'B']),
        'scans': 0, 'hacked': False, 'logs': [],
        'risk': 0, 'detected': False
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🌐 Ağ Topolojisi")
        devices = [
            {'id': 'att', 'name': 'Saldırgan', 'type': 'attacker'},
            {'id': 'srvA', 'name': 'Sunucu A', 'type': 'server', 'ip': '10.0.1.10'},
            {'id': 'srvB', 'name': 'Sunucu B', 'type': 'server', 'ip': '10.0.1.11'}
        ]
        edges = [('att', 'srvA'), ('att', 'srvB')]
        highlight = None
        compromised = []
        if state['hacked']:
            compromised = ['srvA' if state['real_server'] == 'A' else 'srvB']
        elif state['detected']:
            compromised = ['srvB' if state['real_server'] == 'A' else 'srvA']
        
        fig = create_advanced_network_graph(devices, edges, compromised_nodes=compromised)
        st.plotly_chart(fig, use_container_width=True)
        
        st.info(f"💡 İpucu: Sunuculardan biri gerçek, diğeri bal küpü. Gerçek sunucu HTTP başlığında 'X-Real-Server: true' döndürür.")
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Keşif Terminali")
        cmd = st.text_input("Komut:", key="1c_cmd", placeholder="tara / detayli_tara SUNUCU / exploit SUNUCU")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("tara"):
                state['logs'].append("[TARAMA] İki sunucu tespit edildi:")
                state['logs'].append("  Sunucu A: 10.0.1.10 (Port 80 açık)")
                state['logs'].append("  Sunucu B: 10.0.1.11 (Port 80 açık)")
                state['risk'] = min(100, state['risk'] + 10)
            elif cmd.startswith("detayli_tara A"):
                if state['real_server'] == 'A':
                    state['logs'].append("[DETAY] Sunucu A: Apache/2.4.49")
                    state['logs'].append("[BAŞLIK] X-Real-Server: true")
                else:
                    state['logs'].append("[DETAY] Sunucu A: Apache/2.4.49")
                    state['logs'].append("[BAŞLIK] X-Real-Server: false (BAL KÜPÜ!)")
                state['risk'] = min(100, state['risk'] + 15)
            elif cmd.startswith("detayli_tara B"):
                if state['real_server'] == 'B':
                    state['logs'].append("[DETAY] Sunucu B: Apache/2.4.49")
                    state['logs'].append("[BAŞLIK] X-Real-Server: true")
                else:
                    state['logs'].append("[DETAY] Sunucu B: Apache/2.4.49")
                    state['logs'].append("[BAŞLIK] X-Real-Server: false (BAL KÜPÜ!)")
                state['risk'] = min(100, state['risk'] + 15)
            elif cmd.startswith("exploit A"):
                if state['real_server'] == 'A':
                    state['hacked'] = True
                    state['logs'].append("[BAŞARI] ✨ Gerçek sunucu ele geçirildi!")
                    st.balloons()
                else:
                    state['detected'] = True
                    state['logs'].append("[TUZAK] 🍯 Bal küpüne yakalandınız!")
                    state['logs'].append("[SONUÇ] IP'niz kalıcı olarak engellendi!")
                    state['risk'] = 100
            elif cmd.startswith("exploit B"):
                if state['real_server'] == 'B':
                    state['hacked'] = True
                    state['logs'].append("[BAŞARI] ✨ Gerçek sunucu ele geçirildi!")
                    st.balloons()
                else:
                    state['detected'] = True
                    state['logs'].append("[TUZAK] 🍯 Bal küpüne yakalandınız!")
                    state['risk'] = 100
            state['scans'] += 1
            ScenarioState.set("s1C", state)
        
        if st.button("🔄 Yeni Oyun", use_container_width=True):
            ScenarioState.reset("s1C", {'real_server':random.choice(['A','B']),'scans':0,'hacked':False,'logs':[],'risk':0,'detected':False})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("1C")
        render_attack_vector_distribution("1C")
        render_auto_pilot_button("1C", "s1C")

def render_1D():
    """1D: İç Sızıntı - Tam İnteraktif"""
    state = ScenarioState.get("s1D", {
        'score': 100, 'detected_dns': [], 'isolated': [],
        'ai_leaks': 0, 'stopped_leaks': 0, 'logs': [],
        'dns_queries': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔍 DLP İzleme Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Tespit Edilen Sızıntı", state['stopped_leaks'])
        st.metric("AI Başarılı Sızıntı", state['ai_leaks'], delta=f"+{state['ai_leaks']}", delta_color="inverse")
        
        st.subheader("📊 DNS Sorgu Analizi")
        if state['dns_queries']:
            df = pd.DataFrame(state['dns_queries'][-10:])
            st.dataframe(df, use_container_width=True)
    
    with col2:
        st.subheader("🛡️ Olay Müdahale")
        if st.button("▶️ Yeni DNS Sorgusu", use_container_width=True):
            is_malicious = random.random() < 0.4
            domain = f"{''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=random.randint(5,30)))}.exfil.com" if is_malicious else f"www.meşru-site-{random.randint(1,100)}.com"
            
            query = {'domain': domain, 'length': len(domain), 'suspicious': is_malicious, 'time': datetime.now().strftime('%H:%M:%S')}
            state['dns_queries'].append(query)
            
            if is_malicious:
                state['logs'].append(f"[ŞÜPHELİ] ⚠️ Uzun DNS sorgusu: {domain[:30]}...")
            else:
                state['logs'].append(f"[NORMAL] DNS sorgusu: {domain}")
            
            ScenarioState.set("s1D", state)
        
        suspect = st.selectbox("Şüpheli sorgu seç:", [q['domain'][:40] for q in state['dns_queries'] if q['suspicious']] or ["Yok"])
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🚫 İzole Et", use_container_width=True) and suspect != "Yok":
                state['stopped_leaks'] += 1
                state['score'] = min(100, state['score'] + 15)
                state['logs'].append(f"[MÜDAHALE] ✅ {suspect[:25]}... izole edildi!")
                ScenarioState.set("s1D", state)
        with c2:
            if st.button("⚠️ Yanlış Alarm", use_container_width=True):
                state['score'] = max(0, state['score'] - 20)
                state['logs'].append("[HATA] ❌ Meşru sorgu yanlışlıkla engellendi!")
                ScenarioState.set("s1D", state)
        
        if st.button("🤖 AI Sızıntı Dene", use_container_width=True):
            if state['stopped_leaks'] < 3:
                state['ai_leaks'] += 1
                state['score'] = max(0, state['score'] - 25)
                state['logs'].append("[SIZINTI] 🔴 AI veri sızdırmayı başardı!")
            else:
                state['logs'].append("[ENGELLENDİ] 🟢 AI sızıntısı durduruldu!")
            ScenarioState.set("s1D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("1D")
        render_attack_vector_distribution("1D")
        render_auto_pilot_button("1D", "s1D")


def render_1E():
    """1E: Kablosuz Gölgeler - Tam İnteraktif"""
    state = ScenarioState.get("s1E", {
        'wifi_type': random.choice(['WEP', 'WPA2', 'WPA3']),
        'signal': random.randint(30, 90), 'devices': [],
        'captured_packets': 0, 'detected': False,
        'cookie_stolen': False, 'logs': []
    })
    
    if not state['devices']:
        state['devices'] = [
            {'mac': generate_mac(), 'name': 'iPhone 15', 'signal': random.randint(50,100)},
            {'mac': generate_mac(), 'name': 'MacBook Pro', 'signal': random.randint(40,90)},
            {'mac': generate_mac(), 'name': 'POS Terminal', 'signal': random.randint(60,95)},
            {'mac': generate_mac(), 'name': 'Samsung S24', 'signal': random.randint(30,80)}
        ]
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📶 Wi-Fi Ortamı")
        st.metric("Ağ Tipi", state['wifi_type'])
        st.metric("Sinyal Gücü", f"%{state['signal']}")
        st.metric("Yakalanan Paket", state['captured_packets'])
        
        if state['wifi_type'] == 'WEP':
            st.error("⚠️ WEP - Kolay kırılabilir!")
        elif state['wifi_type'] == 'WPA2':
            st.warning("⚡ WPA2 - Orta güvenlik")
        else:
            st.success("🔒 WPA3 - Yüksek güvenlik")
        
        st.subheader("📱 Bağlı Cihazlar")
        for d in state['devices']:
            st.write(f"📱 {d['name']} ({d['mac'][:8]}...) - Sinyal: %{d['signal']}")
    
    with col2:
        st.subheader("💻 Saldırı Terminali")
        cmd = st.text_input("Komut:", key="1e_cmd", 
                           placeholder="dinle / deauth HEDEF / cookie_cal / mac_degistir")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("dinle"):
                state['captured_packets'] += random.randint(5, 20)
                state['logs'].append(f"[DİNLEME] {state['captured_packets']} paket yakalandı")
                if state['captured_packets'] > 50 and state['wifi_type'] == 'WEP':
                    state['logs'].append("[ZAFİYET] WEP anahtarı kırılabilir seviyede!")
            elif cmd.startswith("deauth"):
                target = cmd.split()[-1] if len(cmd.split()) > 1 else "iPhone"
                state['logs'].append(f"[DEAUTH] {target} hedefine saldırı...")
                if random.random() < 0.3:
                    state['detected'] = True
                    state['logs'].append("[ALARM] WIDS sizi tespit etti!")
            elif cmd.startswith("cookie_cal"):
                if state['captured_packets'] > 30 and not state['detected']:
                    state['cookie_stolen'] = True
                    state['logs'].append("[BAŞARI] 🍪 Oturum çerezi ele geçirildi!")
                    st.balloons()
                else:
                    state['logs'].append("[HATA] Yetersiz paket veya tespit edildiniz!")
            elif cmd.startswith("mac_degistir"):
                new_mac = generate_mac()
                state['logs'].append(f"[MAC] Yeni adres: {new_mac}")
                state['detected'] = False
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s1E", state)
        
        if st.button("🔄 Yeni Ağ", use_container_width=True):
            ScenarioState.reset("s1E", {'wifi_type':random.choice(['WEP','WPA2','WPA3']),
                                        'signal':random.randint(30,90),'devices':[],
                                        'captured_packets':0,'detected':False,'cookie_stolen':False,'logs':[]})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("1E")
        render_attack_vector_distribution("1E")
        render_auto_pilot_button("1E", "s1E")

# --- SEVİYE 2 TAM İNTERAKTİF SENARYOLAR ---

def render_2A():
    """2A: Gölge Tarama - Tam İnteraktif"""
    state = ScenarioState.get("s2A", {
        'risk': 0, 'scanned_ports': [], 'vuln_found': False,
        'exploited': False, 'logs': [], 'stealth_mode': False,
        'normal_behavior': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🕵️ IDS Durumu")
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski", thresholds=(40,70))
        st.plotly_chart(risk_fig, use_container_width=True)
        
        if state['risk'] > 70:
            st.error("🚨 KRİTİK: Tespit edilmek üzeresiniz!")
        elif state['risk'] > 40:
            st.warning("⚠️ DİKKAT: IDS şüpheleniyor")
        else:
            st.success("🟢 Gizli: Normal trafik olarak görünüyorsunuz")
        
        st.metric("Normal Davranış Puanı", state['normal_behavior'])
    
    with col2:
        st.subheader("💻 Gizli Tarama Terminali")
        cmd = st.text_input("Komut:", key="2a_cmd",
                           placeholder="gizli_tara / normal_gezin / exploit / durum")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("gizli_tara"):
                if state['normal_behavior'] >= 2:
                    ports = random.sample([22,80,443,3306,8080], 3)
                    state['scanned_ports'] = ports
                    state['logs'].append(f"[GİZLİ] Portlar tarandı: {ports}")
                    state['logs'].append("[BULGU] Port 8080'de Jenkins servisi tespit edildi")
                    state['vuln_found'] = True
                    state['risk'] = min(100, state['risk'] + 15)
                else:
                    state['logs'].append("[HATA] Önce normal kullanıcı gibi gezinmelisiniz!")
                    state['risk'] = min(100, state['risk'] + 30)
            elif cmd.startswith("normal_gezin"):
                state['normal_behavior'] += 1
                state['logs'].append(f"[NORMAL] Web sitesinde geziniyorsunuz... (Puan: {state['normal_behavior']})")
                state['risk'] = max(0, state['risk'] - 10)
            elif cmd.startswith("exploit") and state['vuln_found']:
                if state['risk'] < 70:
                    state['exploited'] = True
                    state['logs'].append("[BAŞARI] ✨ Jenkins exploit başarılı!")
                    state['logs'].append("[VERİ] Müşteri veritabanı ele geçirildi!")
                    st.balloons()
                else:
                    state['logs'].append("[ALARM] IDS sizi tespit etti! Bağlantı kesildi!")
                    state['risk'] = 100
            elif cmd.startswith("durum"):
                state['logs'].append(f"[DURUM] Risk: %{state['risk']} | Normal Puan: {state['normal_behavior']}")
            else:
                state['logs'].append("[HATA] Bilinmeyen komut!")
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s2A", state)
        
        if st.button("🔄 Sıfırla", use_container_width=True):
            ScenarioState.reset("s2A", {'risk':0,'scanned_ports':[],'vuln_found':False,'exploited':False,'logs':[],'stealth_mode':False,'normal_behavior':0})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("2A")
        render_attack_heatmap("2A")
        render_attack_vector_distribution("2A")
        render_world_attack_map("2A")
        render_auto_pilot_button("2A", "s2A")

def render_2B():
    """2B: IDS Komuta Merkezi - Tam İnteraktif"""
    state = ScenarioState.get("s2B", {
        'score': 100, 'alerts': [], 'resolved': 0,
        'false_positives': 0, 'missed': 0, 'logs': []
    })
    
    if not state['alerts']:
        for _ in range(5):
            state['alerts'].append({
                'id': random.randint(1000,9999),
                'type': random.choice(['Port Tarama', 'SQL Enjeksiyon', 'XSS', 'Brute Force', 'DNS Tünel']),
                'severity': random.choice(['Düşük', 'Orta', 'Yüksek', 'Kritik']),
                'real': random.random() < 0.6,
                'time': datetime.now().strftime('%H:%M:%S')
            })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📋 SIEM Uyarı Kuyruğu")
        st.metric("SOC Puanı", state['score'])
        st.metric("Çözülen", state['resolved'])
        st.metric("Kaçırılan", state['missed'], delta=f"+{state['missed']}", delta_color="inverse")
        st.metric("Yanlış Pozitif", state['false_positives'])
        
        st.subheader("🚨 Aktif Uyarılar")
        for alert in state['alerts'][:5]:
            sev_color = {'Düşük':'🟢','Orta':'🟡','Yüksek':'🟠','Kritik':'🔴'}[alert['severity']]
            st.write(f"{sev_color} [{alert['id']}] {alert['type']} - {alert['severity']}")
    
    with col2:
        st.subheader("🛡️ Müdahale Paneli")
        alert_ids = [f"[{a['id']}] {a['type']}" for a in state['alerts']]
        selected = st.selectbox("Uyarı seç:", alert_ids) if alert_ids else None
        
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("✅ Gerçek Tehdit", use_container_width=True) and selected:
                alert_id = int(selected.split(']')[0].replace('[',''))
                alert = next((a for a in state['alerts'] if a['id'] == alert_id), None)
                if alert:
                    if alert['real']:
                        state['resolved'] += 1
                        state['score'] = min(100, state['score'] + 10)
                        state['logs'].append(f"[BAŞARILI] ✅ {alert['type']} engellendi!")
                    else:
                        state['false_positives'] += 1
                        state['score'] = max(0, state['score'] - 15)
                        state['logs'].append(f"[YANLIŞ] ❌ {alert['type']} yanlış alarmdı!")
                    state['alerts'].remove(alert)
        with c2:
            if st.button("⏭️ Yoksay", use_container_width=True) and selected:
                alert_id = int(selected.split(']')[0].replace('[',''))
                alert = next((a for a in state['alerts'] if a['id'] == alert_id), None)
                if alert:
                    if alert['real']:
                        state['missed'] += 1
                        state['score'] = max(0, state['score'] - 25)
                        state['logs'].append(f"[KAÇIRILDI] 🔴 {alert['type']} saldırısı başarılı!")
                    state['alerts'].remove(alert)
        with c3:
            if st.button("🔄 Yeni Uyarılar", use_container_width=True):
                for _ in range(3):
                    state['alerts'].append({
                        'id': random.randint(1000,9999),
                        'type': random.choice(['Port Tarama', 'SQL Enjeksiyon', 'XSS', 'Brute Force', 'DNS Tünel']),
                        'severity': random.choice(['Düşük', 'Orta', 'Yüksek', 'Kritik']),
                        'real': random.random() < 0.6,
                        'time': datetime.now().strftime('%H:%M:%S')
                    })
        
        ScenarioState.set("s2B", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("2B")
        render_attack_heatmap("2B")
        render_attack_vector_distribution("2B")
        render_world_attack_map("2B")
        render_auto_pilot_button("2B", "s2B")

def render_2C():
    """2C: WAF Atlatma - Tam İnteraktif"""
    state = ScenarioState.get("s2C", {
        'risk': 0, 'waf_blocks': 0, 'bypass_found': False,
        'admin_accessed': False, 'logs': [], 'techniques_tried': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🧱 WAF Durumu")
        risk_fig = create_cyber_gauge(state['risk'], "WAF Tespit Riski", thresholds=(35,65))
        st.plotly_chart(risk_fig, use_container_width=True)
        st.metric("Engellenen İstek", state['waf_blocks'])
        
        if state['bypass_found']:
            st.success("🔓 WAF atlatma tekniği bulundu!")
        
        st.subheader("🛠️ Denenen Teknikler")
        for t in state['techniques_tried']:
            st.write(f"• {t}")
    
    with col2:
        st.subheader("💻 SQL Enjeksiyon Terminali")
        cmd = st.text_input("Komut:", key="2c_cmd",
                           placeholder="test_basic / test_encoded / test_time / test_union / exploit")
        
        if st.button("▶️ Gönder", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd == "test_basic":
                state['logs'].append("[TEST] ' OR '1'='1 --")
                state['logs'].append("[WAF] 🚫 Engellendi! (İmza tespiti)")
                state['waf_blocks'] += 1
                state['risk'] = min(100, state['risk'] + 20)
                state['techniques_tried'].append("Temel SQLi - Başarısız")
            elif cmd == "test_encoded":
                state['logs'].append("[TEST] %27%20OR%20%271%27%3D%271 --")
                if state['waf_blocks'] >= 2:
                    state['logs'].append("[WAF] 🚫 URL decode sonrası engellendi!")
                    state['waf_blocks'] += 1
                    state['risk'] = min(100, state['risk'] + 15)
                else:
                    state['logs'].append("[BAŞARI] ✅ Kodlama ile atlatıldı!")
                    state['bypass_found'] = True
                state['techniques_tried'].append("URL Kodlama")
            elif cmd == "test_time":
                state['logs'].append("[TEST] ' OR SLEEP(5) --")
                if state['bypass_found']:
                    state['logs'].append("[BAŞARI] ✅ Zaman tabanlı kör SQLi çalıştı!")
                    state['admin_accessed'] = True
                    st.balloons()
                else:
                    state['logs'].append("[WAF] 🚫 Zaman tabanlı tespit edildi!")
                state['techniques_tried'].append("Zaman Tabanlı Kör SQLi")
            elif cmd == "exploit" and state['bypass_found']:
                state['admin_accessed'] = True
                state['logs'].append("[BAŞARI] 🏆 Admin paneline erişildi!")
                st.balloons()
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s2C", state)
        
        if st.button("🔄 Sıfırla", use_container_width=True):
            ScenarioState.reset("s2C", {'risk':0,'waf_blocks':0,'bypass_found':False,'admin_accessed':False,'logs':[],'techniques_tried':[]})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("2C")
        render_attack_heatmap("2C")
        render_attack_vector_distribution("2C")
        render_auto_pilot_button("2C", "s2C")


def render_2D():
    """2D: Oltalama Savunması - Tam İnteraktif"""
    state = ScenarioState.get("s2D", {
        'score': 100, 'emails': [], 'detected': 0,
        'missed': 0, 'false_positives': 0, 'logs': []
    })
    
    if not state['emails']:
        subjects = [
            ("Acil: Maaş Artışı Onayı", True),
            ("Fatura #2024-0891", True),
            ("Haftalık Ekip Toplantısı", False),
            ("Müşteri Sözleşmesi Güncelleme", False),
            ("CEO'dan Önemli Duyuru", True),
            ("Yıllık İzin Onayı", False),
            ("Şüpheli Hesap Aktivitesi", True)
        ]
        for subj, is_phish in random.sample(subjects, 5):
            state['emails'].append({
                'subject': subj,
                'from': f"{random.choice(['ceo','hr','it','muhasebe'])}@sirket.com" if is_phish else f"gercek@{random.choice(['musteri','tedarikci','partner'])}.com",
                'phishing': is_phish,
                'time': datetime.now().strftime('%H:%M:%S')
            })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📧 E-posta Güvenlik Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Tespit Edilen", state['detected'])
        st.metric("Kaçırılan", state['missed'], delta=f"+{state['missed']}", delta_color="inverse")
    
    with col2:
        st.subheader("📬 Gelen Kutusu")
        for i, email in enumerate(state['emails'][:5]):
            icon = "🎣" if email['phishing'] else "📄"
            st.write(f"{icon} **{email['subject']}** - Gönderen: {email['from']}")
            
            c1, c2 = st.columns(2)
            with c1:
                if st.button(f"🚫 Engelle #{i}", key=f"block_{i}"):
                    if email['phishing']:
                        state['detected'] += 1
                        state['score'] = min(100, state['score'] + 10)
                        state['logs'].append(f"[DOĞRU] ✅ '{email['subject']}' oltalama tespit edildi!")
                    else:
                        state['false_positives'] += 1
                        state['score'] = max(0, state['score'] - 20)
                        state['logs'].append(f"[YANLIŞ] ❌ '{email['subject']}' meşru e-postaydı!")
                    state['emails'].remove(email)
            with c2:
                if st.button(f"✅ İzin Ver #{i}", key=f"allow_{i}"):
                    if email['phishing']:
                        state['missed'] += 1
                        state['score'] = max(0, state['score'] - 30)
                        state['logs'].append(f"[KAÇIRILDI] 🔴 '{email['subject']}' oltalama atlandı!")
                    else:
                        state['logs'].append(f"[NORMAL] '{email['subject']}' meşru e-posta")
                    state['emails'].remove(email)
            st.markdown("---")
        
        ScenarioState.set("s2D", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("2D")
        render_attack_vector_distribution("2D")
        render_auto_pilot_button("2D", "s2D")

def render_2E():
    """2E: Bulut Kalesi - Tam İnteraktif"""
    state = ScenarioState.get("s2E", {
        'score': 100, 'buckets': [], 'fixed': 0,
        'leaked': 0, 'logs': []
    })
    
    if not state['buckets']:
        for _ in range(5):
            state['buckets'].append({
                'name': f"s3-bucket-{random.choice(['prod','dev','backup','logs','media'])}-{random.randint(100,999)}",
                'public': random.random() < 0.4,
                'data': random.choice(['Müşteri Verisi', 'Log Dosyası', 'Konfigürasyon', 'Medya', 'Yedek']),
                'risk': random.choice(['Düşük', 'Orta', 'Yüksek', 'Kritik'])
            })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("☁️ AWS Güvenlik Paneli")
        st.metric("Uyumluluk Puanı", state['score'])
        st.metric("Düzeltilen", state['fixed'])
        st.metric("Sızıntı", state['leaked'], delta=f"+{state['leaked']}", delta_color="inverse")
        
        st.subheader("🪣 S3 Bucket'ları")
        for b in state['buckets']:
            icon = "🔓" if b['public'] else "🔒"
            st.write(f"{icon} {b['name']} - {b['data']} ({b['risk']})")
    
    with col2:
        st.subheader("🛠️ Düzeltme Paneli")
        bucket_names = [b['name'] for b in state['buckets'] if b['public']]
        selected = st.selectbox("Açık bucket seç:", bucket_names) if bucket_names else None
        
        if st.button("🔒 Bucket'ı Kapat", use_container_width=True) and selected:
            for b in state['buckets']:
                if b['name'] == selected:
                    b['public'] = False
                    state['fixed'] += 1
                    state['score'] = min(100, state['score'] + 15)
                    state['logs'].append(f"[DÜZELTİLDİ] ✅ {selected} kapatıldı!")
        
        if st.button("🤖 AI Tara", use_container_width=True):
            new_public = random.random() < 0.3
            if new_public:
                state['buckets'].append({
                    'name': f"s3-bucket-yeni-{random.randint(100,999)}",
                    'public': True,
                    'data': random.choice(['Finansal Veri', 'Şifreler', 'API Anahtarları']),
                    'risk': 'Kritik'
                })
                state['logs'].append("[BULUNDU] 🔴 Yeni açık bucket tespit edildi!")
            
            if any(b['public'] for b in state['buckets']):
                state['leaked'] += 1
                state['score'] = max(0, state['score'] - 20)
                state['logs'].append("[SIZINTI] ⚠️ AI açık bucket'tan veri çekti!")
        
        ScenarioState.set("s2E", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("2E")
        render_attack_vector_distribution("2E")
        render_service_dependency_graph("2E")
        render_auto_pilot_button("2E", "s2E")
# --- SEVİYE 3 TAM İNTERAKTİF SENARYOLAR ---

def render_3A():
    """3A: VPN Kırıcı - Tam İnteraktif"""
    state = ScenarioState.get("s3A", {
        'vpn_type': random.choice(['IPsec-AES128', 'IPsec-AES256', 'OpenVPN', 'WireGuard']),
        'packets_captured': 0, 'key_broken': False,
        'data_stolen': False, 'logs': [], 'attempts': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔐 VPN Analizi")
        st.metric("VPN Tipi", state['vpn_type'])
        st.metric("Yakalanan Paket", state['packets_captured'])
        
        strength = {'IPsec-AES128': 40, 'IPsec-AES256': 70, 'OpenVPN': 60, 'WireGuard': 90}
        strength_fig = create_cyber_gauge(strength.get(state['vpn_type'], 50), "Şifreleme Gücü")
        st.plotly_chart(strength_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Kriptanaliz Terminali")
        cmd = st.text_input("Komut:", key="3a_cmd",
                           placeholder="yakala / analiz_et / kirilma_dene / exploit")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("yakala"):
                state['packets_captured'] += random.randint(10, 30)
                state['logs'].append(f"[YAKALAMA] Toplam {state['packets_captured']} paket")
            elif cmd.startswith("analiz_et"):
                if state['vpn_type'] == 'IPsec-AES128':
                    state['logs'].append("[ANALİZ] Zayıf Diffie-Hellman grubu tespit edildi!")
                    state['logs'].append("[ZAFİYET] Logjam saldırısı mümkün")
                elif state['packets_captured'] > 50:
                    state['logs'].append("[ANALİZ] Anahtar değişiminde zayıflık bulundu")
                else:
                    state['logs'].append("[ANALİZ] Henüz yeterli paket yok")
            elif cmd.startswith("kirilma_dene"):
                state['attempts'] += 1
                if state['vpn_type'] == 'IPsec-AES128' and state['packets_captured'] > 30:
                    state['key_broken'] = True
                    state['logs'].append("[BAŞARI] 🔓 VPN anahtarı kırıldı!")
                elif state['attempts'] >= 3:
                    state['logs'].append("[HATA] Çok fazla deneme, tespit edildiniz!")
                else:
                    state['logs'].append("[DENEME] Başarısız, daha fazla paket gerekli")
            elif cmd.startswith("exploit") and state['key_broken']:
                state['data_stolen'] = True
                state['logs'].append("[BAŞARI] 🏆 Finansal raporlar ele geçirildi!")
                st.balloons()
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s3A", state)
        
        if st.button("🔄 Yeni VPN", use_container_width=True):
            ScenarioState.reset("s3A", {'vpn_type':random.choice(['IPsec-AES128','IPsec-AES256','OpenVPN','WireGuard']),
                                        'packets_captured':0,'key_broken':False,'data_stolen':False,'logs':[],'attempts':0})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)

        render_performance_comparison("3A")
        render_auto_pilot_button("3A", "s3A")

def render_3B():
    """3B: Fidye Avcısı - Tam İnteraktif"""
    state = ScenarioState.get("s3B", {
        'score': 100, 'infected': 3, 'isolated': 0,
        'recovered': 0, 'logs': [], 'turn': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🏥 Olay Müdahale Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Enfekte Sistem", state['infected'])
        st.metric("İzole Edilen", state['isolated'])
        st.metric("Kurtarılan", state['recovered'])
        
        # Kill chain
        phases = {'Bulaşma': state['infected'] > 0, 'Yayılma': state['infected'] > 2,
                  'Şifreleme': state['turn'] > 2, 'Fidye Talebi': state['turn'] > 4}
        kill_fig = create_kill_chain(phases)
        st.plotly_chart(kill_fig, use_container_width=True)
    
    with col2:
        st.subheader("🛡️ Müdahale")
        action = st.selectbox("Aksiyon:", ["Sunucu İzole Et", "Yedek Geri Yükle", "Ağ Segmentasyonu", "Antivirüs Taraması"])
        
        if st.button("▶️ Uygula", use_container_width=True):
            state['turn'] += 1
            if action == "Sunucu İzole Et":
                state['isolated'] += 1
                state['infected'] = max(0, state['infected'] - 1)
                state['logs'].append("[MÜDAHALE] ✅ Sunucu izole edildi")
            elif action == "Yedek Geri Yükle":
                state['recovered'] += 1
                state['score'] = min(100, state['score'] + 10)
                state['logs'].append("[KURTARMA] ✅ Yedek geri yüklendi")
            elif action == "Ağ Segmentasyonu":
                state['logs'].append("[SAVUNMA] Ağ segmentlere ayrıldı, yayılma yavaşladı")
            elif action == "Antivirüs Taraması":
                state['infected'] = max(0, state['infected'] - random.randint(0, 1))
                state['logs'].append("[TARAMA] Antivirüs taraması tamamlandı")
            
            if state['infected'] > 0 and random.random() < 0.4:
                state['infected'] += 1
                state['score'] = max(0, state['score'] - 15)
                state['logs'].append("[YAYILMA] 🔴 Fidye yazılımı yeni sunucuya bulaştı!")
            
            ScenarioState.set("s3B", state)
        
        if st.button("🔄 Sıfırla", use_container_width=True):
            ScenarioState.reset("s3B", {'score':100,'infected':3,'isolated':0,'recovered':0,'logs':[],'turn':0})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("3B")
        render_service_dependency_graph("3B")
        render_auto_pilot_button("3B", "s3B")

def render_3C():
    """3C: PGP Savaşları - Tam İnteraktif"""
    state = ScenarioState.get("s3C", {
        'score': 100, 'keys_distributed': 0, 'encrypted_ratio': 0,
        'mitm_attempts': 0, 'mitm_success': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔐 PGP Altyapı Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Dağıtılan Anahtar", state['keys_distributed'])
        st.metric("Şifreli Oranı", f"%{state['encrypted_ratio']}")
        st.metric("MITM Engellenen", state['mitm_attempts'] - state['mitm_success'])
    
    with col2:
        st.subheader("🛡️ Anahtar Yönetimi")
        if st.button("🔑 Anahtar Çifti Dağıt", use_container_width=True):
            state['keys_distributed'] += 1
            state['encrypted_ratio'] = min(100, state['encrypted_ratio'] + 15)
            state['score'] = min(100, state['score'] + 5)
            state['logs'].append("[ANAHTAR] ✅ Yeni PGP anahtarı dağıtıldı")
        
        if st.button("✍️ Anahtar İmzalama Partisi", use_container_width=True):
            state['score'] = min(100, state['score'] + 10)
            state['logs'].append("[GÜVEN] Anahtarlar imzalandı, güven ağı güçlendi")
        
        if st.button("🤖 AI MITM Dene", use_container_width=True):
            state['mitm_attempts'] += 1
            if state['keys_distributed'] < 3 or state['encrypted_ratio'] < 50:
                state['mitm_success'] += 1
                state['score'] = max(0, state['score'] - 20)
                state['logs'].append("[SALDIRI] 🔴 AI ortadaki adam saldırısı başarılı!")
            else:
                state['logs'].append("[ENGELLENDİ] ✅ MITM saldırısı tespit edildi!")
        
        ScenarioState.set("s3C", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("3C")
        render_auto_pilot_button("3C", "s3C")

def render_3D():
    """3D: Kuantum Geçişi - Tam İnteraktif"""
    state = ScenarioState.get("s3D", {
        'legacy_found': False, 'quantum_progress': 0,
        'exploited': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔬 Kripto Analiz")
        categories = ['RSA-2048', 'ECC', 'AES-256', 'Kyber', 'Dilithium', 'SHA-256']
        values = [60, 70, 85, 95, 90, 75]
        radar_fig = create_radar_chart(categories, values, "Algoritma Güç Karşılaştırması")
        st.plotly_chart(radar_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Kuantum Terminali")
        cmd = st.text_input("Komut:", key="3d_cmd", placeholder="tara_eski / shor_atağı / exploit")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("tara_eski"):
                if random.random() < 0.5:
                    state['legacy_found'] = True
                    state['logs'].append("[BULGU] SHA-1 imzalı eski güncelleme sunucusu bulundu!")
                else:
                    state['logs'].append("[TARAMA] Henüz zayıf sistem bulunamadı...")
            elif cmd.startswith("shor_atağı") and state['legacy_found']:
                state['quantum_progress'] += 40
                state['logs'].append(f"[SHOR] Kuantum çözümleme: %{state['quantum_progress']}")
                if state['quantum_progress'] >= 80:
                    state['logs'].append("[BAŞARI] 🔓 RSA anahtarı kuantum ile kırıldı!")
            elif cmd.startswith("exploit") and state['quantum_progress'] >= 80:
                state['exploited'] = True
                state['logs'].append("[BAŞARI] 🏆 Zararlı güncelleme enjekte edildi!")
                st.balloons()
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s3D", state)
        
        if st.button("🔄 Sıfırla", use_container_width=True):
            ScenarioState.reset("s3D", {'legacy_found':False,'quantum_progress':0,'exploited':False,'logs':[]})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("3D")
        render_auto_pilot_button("3D", "s3D")

def render_3E():
    """3E: Zincir Kırıcı - Tam İnteraktif"""
    state = ScenarioState.get("s3E", {
        'contract_analyzed': False, 'reentrancy_found': False,
        'funds_stolen': 0, 'detected': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("⛓️ Blockchain Durumu")
        st.metric("Havuz Bakiyesi", f"{1000 - state['funds_stolen']} ETH")
        st.metric("Çalınan Fon", f"{state['funds_stolen']} ETH")
        
        if state['detected']:
            st.error("🚨 Oracle tarafından tespit edildiniz!")
    
    with col2:
        st.subheader("💻 Solidity Terminali")
        cmd = st.text_input("Komut:", key="3e_cmd",
                           placeholder="analiz_et / reentrancy_test / flash_loan / exploit")
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {cmd}")
            if cmd.startswith("analiz_et"):
                state['contract_analyzed'] = True
                state['logs'].append("[ANALİZ] Akıllı kontrat incelendi")
                if random.random() < 0.6:
                    state['reentrancy_found'] = True
                    state['logs'].append("[ZAFİYET] Reentrancy açığı tespit edildi!")
            elif cmd.startswith("reentrancy_test") and state['reentrancy_found']:
                if random.random() < 0.4:
                    state['detected'] = True
                    state['logs'].append("[TESPİT] Oracle saldırıyı fark etti!")
                else:
                    state['logs'].append("[TEST] Reentrancy mümkün görünüyor")
            elif cmd.startswith("exploit") and state['reentrancy_found'] and not state['detected']:
                stolen = random.randint(50, 200)
                state['funds_stolen'] += stolen
                state['logs'].append(f"[BAŞARI] 🏆 {stolen} ETH çalındı!")
                if state['funds_stolen'] >= 500:
                    st.balloons()
            state['logs'] = state['logs'][-25:]
            ScenarioState.set("s3E", state)
        
        if st.button("🔄 Yeni Kontrat", use_container_width=True):
            ScenarioState.reset("s3E", {'contract_analyzed':False,'reentrancy_found':False,'funds_stolen':0,'detected':False,'logs':[]})
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs']) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("3E")
        render_auto_pilot_button("3E", "s3E")

# ============================================
# SENARYO YÖNLENDİRME HARİTASI
# ============================================

SCENARIO_RENDERERS = {
    "1A": render_1A, "1B": render_1B, "1C": render_1C, "1D": render_1D, "1E": render_1E,
    "2A": render_2A, "2B": render_2B, "2C": render_2C, "2D": render_2D, "2E": render_2E,
    "3A": render_3A, "3B": render_3B, "3C": render_3C, "3D": render_3D, "3E": render_3E,
}

# ============================================
# PARÇA 2: SEVİYE 4-5-6 (15 SENARYO)
# ============================================

# --- SEVİYE 4 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["4A"] = {
    "title": "4A: Botnet Efendisi - DDoS Saldırısı",
    "role_human": "Saldırgan",
    "role_ai": "Anti-DDoS AI",
    "type": "human_attack",
    "desc": """
Bu senaryoda kendinizi bir botnet operatörü olarak konumlandırıyor, büyük ölçekli bir DDoS saldırısının mimarı oluyorsunuz. Elinizde dünya geneline yayılmış, farklı coğrafi bölgelerden ve farklı IP adreslerinden oluşan bir botnet ordusu bulunmaktadır. Hedefiniz, büyük bir e-ticaret platformunun altyapısını çökertmek ve bu sırada AI tabanlı anti-DDoS sistemini atlatmaktır. AI savunmacı, gelen trafiği sürekli analiz eder; anormal desenleri tespit ettiğinde trafik filtreleme, rate limiting ve CAPTCHA doğrulaması gibi önlemleri devreye alır. Sizin göreviniz, saldırıyı tespit edilmeyecek şekilde katmanlandırmaktır. SYN flood, UDP flood, HTTP flood ve Slowloris gibi farklı saldırı vektörlerini eş zamanlı veya sıralı olarak kullanabilirsiniz. Görsel arayüzde botnet'inizin dünya haritası üzerindeki dağılımı, her bir botun anlık durumu ve hedef sunucunun kaynak kullanımı canlı olarak gösterilir. AI savunmacı, saldırı deseninizi öğrendikçe kendini adapte eder; bu nedenle monoton bir saldırı stratejisi başarısız olur. Başarı, hedef sunucunun CPU ve bellek kullanımını yüzde 95'in üzerine çıkararak hizmet dışı bırakmakla ölçülür. Ancak dikkatli olmalısınız; eğer botnet'inizin çok büyük bir kısmı tespit edilip kara listeye alınırsa, saldırı kapasiteniz düşer ve görev başarısız olur. Bu senaryo, DDoS saldırı türlerini, botnet yönetimini, trafik analizi atlatma tekniklerini ve modern anti-DDoS sistemlerinin çalışma prensiplerini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["4B"] = {
    "title": "4B: DDoS Savunma - Kalkan Operasyonu",
    "role_human": "Savunmacı",
    "role_ai": "Botnet AI",
    "type": "human_defend",
    "desc": """
Rollerin tersine döndüğü bu senaryoda, bir bulut altyapı mühendisi olarak devasa bir DDoS saldırısına karşı savunma yapıyorsunuz. AI kontrollü bir botnet, şirketinizin web uygulamasına karşı çok vektörlü bir saldırı başlatmıştır. SYN flood ile sunucu bağlantı tablosunu doldurmaya çalışırken, eş zamanlı olarak HTTP flood ile uygulama katmanını hedef alır. Elinizde yük dengeleyici (load balancer), web uygulama güvenlik duvarı (WAF), CDN yapılandırması ve otomatik ölçeklendirme (auto-scaling) araçları bulunur. Göreviniz, saldırı trafiğini meşru kullanıcı trafiğinden ayırmak, filtreleme kurallarını optimize etmek ve hizmetin kesintisiz devamını sağlamaktır. AI botnet, saldırı desenini sürekli değiştirir; bir filtreleme kuralı eklediğinizde, botnet IP adreslerini ve saldırı vektörünü değiştirerek uyum sağlar. Kaynakları verimli kullanmalısınız; gereksiz yere çok fazla sunucu ölçeklendirirseniz maliyetler fırlar, az ölçeklendirirseniz hizmet kesintisi yaşanır. Canlı sistem monitöründe CPU, bellek, ağ giriş/çıkış trafiği ve bağlantı sayıları anlık olarak gösterilir. Başarı puanınız; hizmet kesintisi süresi, engellenen saldırı trafiği yüzdesi, yanlış pozitif oranı ve maliyet verimliliğine göre hesaplanır. Bu senaryo, DDoS savunma stratejilerini, yük dengeleme mimarilerini, otomatik ölçeklendirme konfigürasyonlarını ve olay müdahale süreçlerini gerçekçi bir ortamda deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["4C"] = {
    "title": "4C: Amplifikasyon - DNS Büyütme Saldırısı",
    "role_human": "Saldırgan",
    "role_ai": "DNS Güvenlik AI",
    "type": "human_attack",
    "desc": """
DNS amplifikasyon saldırıları, küçük bir istekle büyük bir yanıt oluşturarak trafiği katlayan sofistike DDoS tekniklerindendir. Bu senaryoda, açık DNS çözümleyicilerini (open resolver) kullanarak bir amplifikasyon saldırısı düzenliyorsunuz. Hedef, bir finans kuruluşunun ana web sitesidir. AI savunmacı, DNS trafiğini analiz eden ve anormal sorguları tespit eden özel bir güvenlik sistemidir. Saldırıyı gerçekleştirmek için önce internet üzerindeki açık DNS çözümleyicilerini keşfetmeli, ardından sahte kaynak IP adresleri (spoofing) kullanarak bu çözümleyicilere büyük yanıtlar üretecek sorgular göndermelisiniz. Amplifikasyon faktörü ne kadar yüksek olursa, saldırının etkisi o kadar büyük olur. ANY, DNSSEC veya TXT kayıt sorguları genellikle en yüksek amplifikasyonu sağlar. Görsel arayüzde, amplifikasyon faktörü, kullanılan çözümleyici sayısı ve hedefe ulaşan trafik miktarı canlı olarak gösterilir. AI savunmacı, anormal DNS trafiğini tespit ettiğinde, açık çözümleyicileri kara listeye almaya ve hedef sunucuda DNS yanıt filtrelemesi yapmaya başlar. Siz ise sürekli yeni çözümleyiciler bularak saldırıyı sürdürmelisiniz. Bu senaryo, DNS protokolünün güvenlik açıklarını, IP sahtekarlığının nasıl çalıştığını, amplifikasyon saldırılarının matematiğini ve DNS güvenliği en iyi uygulamalarını öğretir. Başarı, hedef sunucuyu belirli bir süre boyunca hizmet dışı bırakmakla ölçülür.
"""
}
ALL_SCENARIOS["4D"] = {
    "title": "4D: Kapasite Planlama - Yük Testi Mühendisi",
    "role_human": "Savunmacı",
    "role_ai": "Anomali Üretici AI",
    "type": "human_defend",
    "desc": """
Bu senaryo, sistemlerin dayanıklılığını test eden bir performans mühendisi perspektifinden kurgulanmıştır. Şirketinizin yeni lansmanı öncesinde, altyapının beklenen yüksek trafiği kaldırabileceğinden emin olmanız gerekmektedir. AI, gerçek kullanıcı davranışını taklit eden ve aynı zamanda çeşitli anormal yük desenleri oluşturan bir yük testi aracı olarak çalışır. Göreviniz, sistemin darboğazlarını tespit etmek, kaynak tahsisini optimize etmek ve ölçeklendirme politikalarını yapılandırmaktır. AI, normal kullanıcı trafiğinden ani yüklenmelere, coğrafi olarak dengesiz dağılımdan belirli endpoint'lere yönelik yoğun isteklere kadar çeşitli senaryoları simüle eder. Elinizde detaylı sistem metrikleri, yanıt süresi dağılımları, hata oranları ve kaynak kullanım grafikleri bulunur. Her test senaryosundan sonra, sistemin hangi noktada başarısız olduğunu analiz etmeli ve gerekli iyileştirmeleri yapmalısınız. Vertikal ölçeklendirme (daha güçlü sunucu) mi, yoksa horizontal ölçeklendirme (daha fazla sunucu) mi yapacağınıza karar vermelisiniz. Ayrıca veritabanı bağlantı havuzu, önbellek stratejisi ve CDN yapılandırması gibi parametreleri de optimize etmeniz gerekir. Başarı; sistemin belirlenen eşik değerlerin altında yanıt süresiyle, sıfır hata ile maksimum kaç eş zamanlı kullanıcıyı kaldırabildiğiyle ölçülür. Bu senaryo, performans mühendisliği, kapasite planlaması, darboğaz analizi ve ölçeklenebilir mimari tasarımı konularında pratik deneyim kazandırır.
"""
}
ALL_SCENARIOS["4E"] = {
    "title": "4E: Bulut Patlaması - CDN Stratejisi",
    "role_human": "Savunmacı",
    "role_ai": "Küresel Trafik AI",
    "type": "human_defend",
    "desc": """
Küresel ölçekte hizmet veren bir platformun altyapı mühendisi olarak, dünyanın farklı bölgelerinden gelen ani trafik patlamalarına karşı savunma yapıyorsunuz. AI, gerçek dünya senaryolarını simüle eder: bir sosyal medya fenomeninin sitenizi paylaşması sonucu oluşan ani trafik artışı, belirli bir bölgede internet kesintisi, veya rakip bir firmanın yaptığı promosyon nedeniyle kullanıcıların topluca sitenize yönelmesi. Elinizde CDN yapılandırması, edge sunucu yerleşimleri, Anycast DNS ve trafik yönlendirme politikaları bulunur. Göreviniz, dünya haritası üzerinde canlı olarak gösterilen trafik akışlarını analiz ederek, CDN önbellek kurallarını optimize etmek, origin sunucuları korumak ve kullanıcı deneyimini tutarlı tutmaktır. AI, beklenmedik bölgelerden trafik oluşturarak sizi şaşırtmaya çalışır. Örneğin, normalde düşük trafik gelen bir bölgede ani bir patlama olabilir. Bu durumda CDN edge sunucularınızın kapasitesini artırmalı veya yeni PoP (Point of Presence) noktaları eklemelisiniz. Başarı puanınız; global gecikme süresi ortalaması, cache hit oranı, origin sunucu yükü ve maliyet optimizasyonuna göre hesaplanır. Bu senaryo, CDN mimarilerini, global trafik yönetimini, edge computing kavramlarını ve bulut tabanlı dağıtık sistemlerin optimizasyonunu öğretir.
"""
}

# --- SEVİYE 5 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["5A"] = {
    "title": "5A: Sessiz Sızma - APT Keşif Aşaması",
    "role_human": "Saldırgan",
    "role_ai": "Tehdit İstihbaratı AI",
    "type": "human_attack",
    "desc": """
Gelişmiş kalıcı tehdit (APT) operasyonlarının ilk ve en kritik aşaması olan keşif ve bilgi toplama sürecini simüle eden bu senaryoda, bir ulus devlet destekli saldırgan rolündesiniz. Hedefiniz, savunma sanayinde faaliyet gösteren bir şirketin iç ağına sızmak için gerekli istihbaratı toplamaktır. AI savunmacı, açık kaynak istihbaratı (OSINT) izleme, sosyal medya taraması ve dark web monitörleme yapan gelişmiş bir tehdit istihbarat platformudur. Göreviniz, hedef şirket hakkında mümkün olduğunca fazla bilgi toplamak, çalışan profillerini çıkarmak, kullanılan teknolojileri belirlemek ve potansiyel saldırı vektörlerini haritalandırmaktır. LinkedIn üzerinden çalışanları tespit edebilir, iş ilanlarından kullanılan teknoloji stack'ini öğrenebilir, şirketin Github repolarındaki yanlışlıkla commit edilmiş credential'ları bulabilir veya DNS zone transfer zafiyetinden alt domain'leri keşfedebilirsiniz. Her keşif aktiviteniz, AI tarafından izlenir ve bir risk skoru oluşturulur. Çok agresif keşif yaparsanız, AI sizi tespit eder ve hedef şirketi uyarır; bu da güvenlik önlemlerinin artırılmasına yol açar. Başarı, yeterli bilgiyi toplayıp bir sonraki aşamaya geçebilecek bir saldırı planı oluşturmakla ölçülür. Bu senaryo, OSINT tekniklerini, pasif ve aktif keşif yöntemlerini, kurumsal ayak izi analizini ve operasyonel güvenliğin (OPSEC) önemini derinlemesine öğretir. Unutmayın, APT operasyonlarında sabır ve gizlilik, teknik beceriden daha önemlidir.
"""
}
ALL_SCENARIOS["5B"] = {
    "title": "5B: SOC Analisti - Tehdit Avı",
    "role_human": "Savunmacı",
    "role_ai": "APT Simülatör AI",
    "type": "human_defend",
    "desc": """
Güvenlik Operasyon Merkezi'nde (SOC) kıdemli bir tehdit avcısı olarak görev yaptığınız bu senaryoda, ağınızda halihazırda aktif olan ancak henüz tespit edilmemiş bir APT saldırganını bulmaya çalışıyorsunuz. AI kontrollü saldırgan, sisteme çoktan sızmış, kalıcılık sağlamış ve yanal hareket için keşif yapmaktadır. Elinizde SIEM logları, endpoint telemetrisi, ağ trafiği kayıtları ve tehdit istihbaratı beslemeleri bulunur. Göreviniz, milyonlarca log kaydı arasından anormal desenleri tespit etmek, şüpheli aktiviteleri ilişkilendirmek ve saldırının tam kapsamını ortaya çıkarmaktır. AI saldırgan, aktivitelerini meşru sistem süreçleri arasına gizler; PowerShell loglarını temizler, zaman damgalarını değiştirir ve trafiğini normal HTTPS akışı içinde kamufle eder. Bu nedenle basit imza tabanlı tespit araçları yetersiz kalır. Davranışsal analiz yapmalı, normalden sapmaları aramalısınız: Bir kullanıcı neden gece yarısı oturum açtı? Bir yazıcı neden dışarıya veri gönderiyor? Domain controller'da neden yeni bir servis hesabı oluşturuldu? Her bulgunuzu bir zaman çizelgesine yerleştirerek saldırının hikayesini oluşturmalısınız. Başarı; saldırının tüm aşamalarını (initial access, persistence, lateral movement, data exfiltration) doğru şekilde rekonstrükte etmek ve saldırganın tüm arka kapılarını temizlemekle ölçülür. Bu senaryo, tehdit avı metodolojilerini, log analizi tekniklerini, SIEM kullanımını ve olay inceleme süreçlerini profesyonel seviyede deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["5C"] = {
    "title": "5C: Zararlı Avı - Malware Analizi",
    "role_human": "Savunmacı",
    "role_ai": "Polimorfik Malware AI",
    "type": "human_defend",
    "desc": """
Bir malware analisti olarak görev yaptığınız bu senaryoda, şirket ağında tespit edilen şüpheli bir dosyayı analiz etmekle görevlendirildiniz. AI kontrollü zararlı yazılım, polimorfik yapısıyla her çalıştırıldığında kodunu değiştirir, anti-sandbox teknikleri kullanır ve analiz ortamlarını tespit etmeye çalışır. Elinizde statik analiz araçları (hex editor, disassembler, string analizi), dinamik analiz ortamı (sandbox, debugger) ve ağ trafiği analiz araçları bulunur. Göreviniz, zararlı yazılımın yeteneklerini, komuta kontrol (C2) sunucusunu, şifreleme algoritmasını ve kalıcılık mekanizmasını tespit etmektir. AI malware, analiz edildiğini fark ederse kendini imha edebilir veya yanıltıcı davranışlar sergileyebilir. Bu nedenle dikkatli bir metodoloji izlemelisiniz. Önce güvenli bir ortamda statik analiz yapmalı, dosyanın import ettiği kütüphaneleri, embedded string'leri ve PE header bilgilerini incelemelisiniz. Ardından kontrollü bir sandbox'ta çalıştırarak ağ bağlantılarını, dosya sistemi değişikliklerini ve process enjeksiyonlarını gözlemlemelisiniz. Bulgularınızı bir tehdit raporunda toplamalısınız. Başarı puanınız; tespit edilen IoC (Indicators of Compromise) sayısı, C2 sunucusunun deşifre edilmesi, malware ailesinin doğru tanımlanması ve analiz süresi ile ölçülür. Bu senaryo, malware analizi metodolojilerini, tersine mühendislik temellerini, sandbox kullanımını ve tehdit istihbaratı üretimini öğretir.
"""
}
ALL_SCENARIOS["5D"] = {
    "title": "5D: Yetki Yükseltme - Privilege Escalation",
    "role_human": "Saldırgan",
    "role_ai": "EDR AI",
    "type": "human_attack",
    "desc": """
Sisteme düşük yetkili bir kullanıcı olarak erişim sağladıktan sonra, yönetici yetkilerine (root/Administrator) yükselmek APT operasyonlarının kritik bir aşamasıdır. Bu senaryoda, ele geçirdiğiniz sınırlı bir hesaptan domain admin yetkisine ulaşmaya çalışıyorsunuz. AI savunmacı, Endpoint Detection and Response (EDR) çözümü olarak çalışır ve şüpheli yetki yükseltme girişimlerini tespit etmeye programlanmıştır. Elinizde çeşitli yetki yükseltme teknikleri bulunur: SUID binary exploitation, sudo misconfiguration, kernel exploit'leri, token manipulation, DLL hijacking ve service misconfiguration. Hedef sistemde keşif yapmalı, hangi tekniklerin uygulanabilir olduğunu belirlemeli ve EDR'ı tetiklemeyecek en düşük profilli yöntemi seçmelisiniz. Her başarısız deneme, EDR'ın şüphe skorunu artırır ve savunmacının dikkatini çeker. Görsel arayüzde, sistemin zafiyet haritası, EDR'ın mevcut alarm seviyesi ve sizin yetki seviyeniz gösterilir. Başarı, domain admin yetkisine ulaşıp hedef dosyayı (ntds.dit) ele geçirmekle ölçülür. Bu senaryo, işletim sistemi güvenlik mekanizmalarını, yaygın yetki yükseltme tekniklerini, EDR atlatma yöntemlerini ve Windows/Linux güvenlik açıklarını kapsamlı şekilde ele alır.
"""
}
ALL_SCENARIOS["5E"] = {
    "title": "5E: Log Temizleme - Anti-Forensic",
    "role_human": "Saldırgan",
    "role_ai": "Forensic AI",
    "type": "human_attack",
    "desc": """
Başarılı bir sızma sonrası izleri temizlemek, APT operasyonlarının vazgeçilmez bir parçasıdır. Bu senaryoda, hedef sistemdeki varlığınızı gizlemek ve forensic analizi engellemek için anti-forensic teknikleri uyguluyorsunuz. AI savunmacı, sistem loglarını sürekli analiz eden ve anormal değişiklikleri tespit eden bir forensic analiz aracı olarak çalışır. Göreviniz; shell history'sini temizlemek, event log'ları silmek/değiştirmek, dosya zaman damgalarını (timestomping) manipüle etmek, ağ bağlantı loglarını karartmak ve diskteki veri kalıntılarını güvenli şekilde silmektir. Ancak her temizleme işlemi kendi içinde bir iz bırakır; log silme işleminin kendisi loglanır, timestamp değişiklikleri tutarsızlık yaratır. Bu nedenle hangi logları temizleyeceğinizi stratejik olarak seçmelisiniz. Gereksiz yere tüm logları silmek yerine, sadece kendi aktivitelerinizi gizleyecek şekilde hedefli temizlik yapmalısınız. Görsel arayüzde sistemin log yapısı, sizin yaptığınız değişiklikler ve AI'ın tespit skoru canlı olarak gösterilir. Başarı, belirli bir süre boyunca tespit edilmeden sistemde kalabilmekle ölçülür. Bu senaryo, forensic analiz tekniklerini, log yönetimi prensiplerini, anti-forensic yöntemleri ve savunma atlatma stratejilerini derinlemesine öğretir.
"""
}

# --- SEVİYE 6 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["6A"] = {
    "title": "6A: APT Operatörü - Tam Saldırı Zinciri",
    "role_human": "Saldırgan",
    "role_ai": "Gelişmiş Tehdit Avı AI",
    "type": "human_attack",
    "desc": """
Bu, tüm önceki seviyelerin birleştiği zirve senaryosudur. Tam teşekküllü bir APT operatörü olarak, hedef kuruma karşı baştan sona bir saldırı zinciri yürütüyorsunuz. AI savunmacı, derin öğrenme tabanlı bir tehdit avı platformudur ve saldırının her aşamasında sizi tespit etmeye çalışır. Göreviniz; keşif, silahlanma, teslimat, istismar, kurulum, komuta kontrol ve hedefe yönelik eylemler olmak üzere yedi aşamalı kill chain'i tamamlamaktır. Her aşamada farklı teknikler seçebilir, AI'ın dikkatini dağıtmak için yanıltıcı aktiviteler düzenleyebilirsiniz. Keşif aşamasında pasif bilgi toplama veya aktif tarama; teslimat aşamasında spear-phishing veya watering hole; istismar aşamasında zero-day veya bilinen zafiyet; kurulum aşamasında custom malware veya açık kaynak araçlar arasında seçim yapabilirsiniz. Her seçiminiz risk seviyenizi ve başarı şansınızı etkiler. Görsel arayüzde kill chain ilerlemesi, AI tespit risk göstergesi ve ağ topolojisindeki ilerlemeniz canlı olarak gösterilir. Başarı, tüm kill chain'i tamamlayıp hedef veriyi (füzyon reaktörü tasarım dokümanları) ele geçirmekle ölçülür. Bu senaryo, APT operasyonlarının tüm yaşam döngüsünü, stratejik karar verme süreçlerini ve gelişmiş savunma sistemlerini atlatma tekniklerini bütüncül bir şekilde deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["6B"] = {
    "title": "6B: Tehdit Avcısı - APT Müdahale",
    "role_human": "Savunmacı",
    "role_ai": "APT Operatörü AI",
    "type": "human_defend",
    "desc": """
Kurumunuzun baş tehdit avcısı olarak, aktif bir APT saldırısını tespit etmek ve durdurmakla görevlisiniz. AI kontrollü APT operatörü, gelişmiş teknikler kullanarak ağınıza sızmış durumdadır. Elinizde EDR, SIEM, NDR (Network Detection and Response), tehdit istihbaratı platformu ve SOAR (Security Orchestration, Automation and Response) araçları bulunur. Göreviniz, kill chain'in hangi aşamasında olduğunuzu tespit etmek, saldırganın kullandığı teknikleri belirlemek ve müdahale stratejisi geliştirmektir. AI saldırgan, her başarısız girişimden sonra taktik değiştirir; bir arka kapı kapatıldığında başka bir tane açar, bir C2 kanalı engellendiğinde yenisini kurar. Bu nedenle sadece semptomları tedavi etmek yerine, saldırının kök nedenini bulmalı ve saldırganın tüm altyapısını temizlemelisiniz. Yanlış bir müdahale, saldırganın daha da gizlenmesine veya verileri hızla sızdırmasına yol açabilir. Görsel arayüzde kill chain durumu, ağdaki anomali haritası ve müdahale seçenekleri gösterilir. Başarı; saldırganın tüm C2 kanallarını kapatmak, kalıcılık mekanizmalarını temizlemek ve sızmış olabilecek verileri tespit etmekle ölçülür. Bu senaryo, tehdit avı metodolojilerini, olay müdahale süreçlerini ve APT savunma stratejilerini en üst seviyede deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["6C"] = {
    "title": "6C: Yanal Dans - Lateral Movement",
    "role_human": "Saldırgan",
    "role_ai": "Mikro-Segmentasyon AI",
    "type": "human_attack",
    "desc": """
Bir iş istasyonunu ele geçirdikten sonra, ağ içinde yanal hareket ederek hedef sunucuya ulaşmak APT operasyonlarının kalbidir. Bu senaryoda, ele geçirdiğiniz başlangıç noktasından domain controller'a uzanan bir yanal hareket zinciri kurmanız gerekiyor. AI savunmacı, ağı mikro segmentlere ayıran ve segmentler arası trafiği sıkı denetleyen bir güvenlik mimarisini yönetir. Elinizde Pass-the-Hash, Pass-the-Ticket, PsExec, WMI, WinRM, SSH pivoting gibi çeşitli yanal hareket teknikleri bulunur. Her segment geçişinde, AI'ın tespit riski artar. Hangi tekniğin hangi segmentte daha az gürültü çıkaracağını analiz etmeli ve rotanızı buna göre planlamalısınız. Ağ topolojisi görselleştirmesinde, segmentler farklı renklerle gösterilir ve sizin hareketiniz canlı olarak takip edilir. Ayrıca her segmentte farklı güvenlik kontrolleri (IDS, HIPS, application whitelisting) bulunur. Başarı, domain controller'a ulaşıp NTDS.dit dosyasını ele geçirmekle ölçülür. Bu senaryo, Active Directory güvenliğini, yanal hareket tekniklerini, segmentasyon atlatma yöntemlerini ve ağ güvenliği mimarilerini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["6D"] = {
    "title": "6D: Veri Sızdırma - Data Exfiltration",
    "role_human": "Saldırgan",
    "role_ai": "DLP AI",
    "type": "human_attack",
    "desc": """
Hedef veriye ulaştıktan sonra, bu veriyi tespit edilmeden dışarı çıkarmak APT operasyonlarının son kritik aşamasıdır. Bu senaryoda, ele geçirdiğiniz hassas verileri kurum dışına sızdırmaya çalışıyorsunuz. AI savunmacı, Veri Kaybı Önleme (DLP) sistemi olarak çalışır ve anormal veri transferlerini tespit etmeye programlanmıştır. Elinizde çeşitli sızdırma teknikleri bulunur: DNS tünelleme, HTTPS üzerinden sızdırma, e-posta ekleri, steganografi ile resimlere gizleme, parçalı sızdırma (chunking) ve zaman gecikmeli transfer. Her tekniğin farklı bir tespit riski ve hızı vardır. DLP, veri desenlerini (regex, fingerprint) ve transfer hacimlerini analiz eder. Büyük bir veriyi tek seferde sızdırmaya çalışırsanız anında tespit edilirsiniz. Bunun yerine veriyi küçük parçalara bölmeli, farklı protokoller kullanmalı ve normal çalışma saatlerinde, yoğun trafik zamanlarında sızdırma yapmalısınız. Görsel arayüzde sızdırma ilerlemesi, DLP uyarı seviyesi ve ağ trafiği analizi gösterilir. Başarı, verinin tamamını sızdırmakla ölçülür. Bu senaryo, veri sızdırma tekniklerini, DLP atlatma yöntemlerini, ağ trafiği gizleme stratejilerini ve veri güvenliği prensiplerini kapsamlı şekilde öğretir.
"""
}
ALL_SCENARIOS["6E"] = {
    "title": "6E: Son Kale - Kritik Altyapı Savunması",
    "role_human": "Savunmacı",
    "role_ai": "Nation-State APT AI",
    "type": "human_defend",
    "desc": """
Bu senaryo, kritik altyapı savunmasının zirvesini temsil eder. Bir enerji santralinin OT (Operasyonel Teknoloji) ağını koruyan baş güvenlik mühendisi olarak, ulus devlet destekli bir APT grubunun saldırısını püskürtmeye çalışıyorsunuz. AI saldırgan, IT ağından OT ağına sıçramak için gelişmiş teknikler kullanır; air-gap atlatma, tedarik zinciri saldırısı, insan hatalarını istismar etme ve zero-day exploit'ler. Elinizde IT-OT gateway güvenliği, endüstriyel IDS, PLC/DCS güvenlik izleme ve fiziksel güvenlik sistemleri bulunur. OT ağında hata toleransı sıfırdır; yanlış bir müdahale fiziksel hasara veya can kaybına yol açabilir. Bu nedenle her kararınızı çok dikkatli vermelisiniz. AI, önce IT ağında oyalama saldırıları yaparak dikkatinizi dağıtır, ardından OT ağına sızmak için asıl hamleyi yapar. Görsel arayüzde IT ve OT ağları ayrı gösterilir, kritik proses değerleri (sıcaklık, basınç, türbin hızı) canlı olarak izlenir ve güvenlik olayları önceliklendirilir. Başarı; saldırıyı OT ağına sıçramadan durdurmak, kritik proseslerin devamlılığını sağlamak ve saldırganın altyapısını deşifre etmekle ölçülür. Bu senaryo, kritik altyapı güvenliğini, OT/ICS güvenlik prensiplerini, IT-OT entegrasyonunu ve ulusal güvenlik perspektifinden siber savunmayı öğretir.
"""
}

# ============================================
# SEVİYE 4 TAM İNTERAKTİF SENARYOLAR
# ============================================

def render_4A():
    """4A: Botnet Efendisi - DDoS Saldırısı"""
    state = ScenarioState.get("s4A", {
        'botnet_size': 500, 'active_bots': 500, 'target_load': 15,
        'attack_type': None, 'ai_detection': 0, 'logs': [],
        'target_down': False, 'bots_blocked': 0, 'attack_power': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🤖 Botnet Kontrol Paneli")
        st.metric("Toplam Bot", state['botnet_size'])
        st.metric("Aktif Bot", state['active_bots'])
        st.metric("Engellenen Bot", state['bots_blocked'])
        st.metric("Saldırı Gücü", f"{state['attack_power']} Gbps")
        
        detection_fig = create_cyber_gauge(state['ai_detection'], "AI Tespit Seviyesi", thresholds=(40, 70))
        st.plotly_chart(detection_fig, use_container_width=True)
        
        st.subheader("🎯 Hedef Durumu")
        target_fig = create_cyber_gauge(state['target_load'], "Sunucu Yükü %", thresholds=(60, 90))
        st.plotly_chart(target_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Saldırı Terminali")
        
        attack_options = ["SYN Flood", "UDP Flood", "HTTP Flood", "Slowloris", "DNS Amplification"]
        selected_attack = st.selectbox("Saldırı Vektörü:", attack_options)
        
        intensity = st.slider("Saldırı Yoğunluğu", 1, 10, 5)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("🚀 Saldırı Başlat", use_container_width=True):
                state['attack_type'] = selected_attack
                power = intensity * (state['active_bots'] / 100)
                state['attack_power'] = round(power, 1)
                state['target_load'] = min(100, state['target_load'] + int(power * 1.5))
                state['ai_detection'] = min(100, state['ai_detection'] + random.randint(5, 20))
                
                if random.random() < 0.2:
                    blocked = random.randint(10, 50)
                    state['bots_blocked'] += blocked
                    state['active_bots'] = max(0, state['active_bots'] - blocked)
                    state['logs'].append(f"[TESPİT] {blocked} bot AI tarafından engellendi!")
                
                state['logs'].append(f"[SALDIRI] {selected_attack} - {state['attack_power']} Gbps")
                
                if state['target_load'] >= 95:
                    state['target_down'] = True
                    state['logs'].append("[BAŞARI] 🏆 Hedef sunucu çöktü!")
                    st.balloons()
                
                ScenarioState.set("s4A", state)
        
        with c2:
            if st.button("🔄 Taktik Değiştir", use_container_width=True):
                state['ai_detection'] = max(0, state['ai_detection'] - 15)
                state['logs'].append("[TAKTİK] Saldırı vektörü değiştirildi, AI sıfırlandı")
                ScenarioState.set("s4A", state)
        
        with c3:
            if st.button("🔧 Botnet Yenile", use_container_width=True):
                state['active_bots'] = min(state['botnet_size'], state['active_bots'] + 100)
                state['logs'].append("[BOTNET] Yeni botlar aktive edildi")
                ScenarioState.set("s4A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("4A")
        render_attack_heatmap("4A")
        render_world_attack_map("4A")
        render_auto_pilot_button("4A", "s4A")

def render_4B():
    """4B: DDoS Savunma - Kalkan Operasyonu"""
    state = ScenarioState.get("s4B", {
        'score': 100, 'traffic_legit': 60, 'traffic_attack': 40,
        'cpu': 30, 'defenses': [], 'logs': [], 'downtime': 0
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🛡️ Savunma Paneli")
        st.metric("Hizmet Puanı", state['score'])
        st.metric("Meşru Trafik", f"{state['traffic_legit']}%")
        st.metric("Saldırı Trafiği", f"{state['traffic_attack']}%")
        st.metric("Kesinti Süresi", f"{state['downtime']} dk")
        
        cpu_fig = create_cyber_gauge(state['cpu'], "Sunucu CPU")
        st.plotly_chart(cpu_fig, use_container_width=True)
    
    with col2:
        st.subheader("⚙️ Savunma Araçları")
        
        defense = st.selectbox("Savunma seç:", [
            "Rate Limiting", "IP Kara Liste", "CAPTCHA", 
            "CDN Etkinleştir", "WAF Kuralı", "Auto-Scale"
        ])
        
        if st.button("🛡️ Uygula", use_container_width=True):
            if defense not in state['defenses']:
                state['defenses'].append(defense)
            
            effectiveness = len(state['defenses']) * 8
            state['traffic_attack'] = max(0, state['traffic_attack'] - random.randint(5, 15))
            state['cpu'] = max(10, state['cpu'] - random.randint(5, 15))
            
            if random.random() < 0.1:
                state['traffic_legit'] = max(0, state['traffic_legit'] - random.randint(5, 10))
                state['logs'].append("[YANLIŞ POZİTİF] Meşru trafik etkilendi!")
                state['score'] = max(0, state['score'] - 5)
            
            state['score'] = min(100, state['score'] + random.randint(3, 10))
            state['logs'].append(f"[SAVUNMA] {defense} uygulandı")
            ScenarioState.set("s4B", state)
        
        if st.button("🤖 AI Saldırı Başlat", use_container_width=True):
            state['traffic_attack'] = min(100, state['traffic_attack'] + random.randint(10, 30))
            state['cpu'] = min(100, state['cpu'] + random.randint(10, 25))
            
            if state['cpu'] > 90:
                state['downtime'] += 1
                state['score'] = max(0, state['score'] - 15)
                state['logs'].append("[KRİTİK] 🔴 Hizmet kesintisi!")
            
            state['logs'].append("[SALDIRI] AI yeni dalga başlattı")
            ScenarioState.set("s4B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("4B")
        render_attack_heatmap("4B")
        render_world_attack_map("4B")
        render_auto_pilot_button("4B", "s4B")

def render_4C():
    """4C: Amplifikasyon - DNS Büyütme Saldırısı"""
    state = ScenarioState.get("s4C", {
        'resolvers': 0, 'amp_factor': 1, 'target_load': 10,
        'detected': False, 'logs': [], 'success': False
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📡 DNS Amplifikasyon Paneli")
        st.metric("Açık Çözümleyici", state['resolvers'])
        st.metric("Amplifikasyon Faktörü", f"x{state['amp_factor']}")
        st.metric("Hedef Yük", f"%{state['target_load']}")
        
        target_fig = create_cyber_gauge(state['target_load'], "Hedef Sunucu Yükü", thresholds=(50, 85))
        st.plotly_chart(target_fig, use_container_width=True)
    
    with col2:
        st.subheader("💻 Saldırı Terminali")
        
        if st.button("🔍 Açık Çözümleyici Tara", use_container_width=True):
            found = random.randint(5, 30)
            state['resolvers'] += found
            state['logs'].append(f"[KEŞİF] {found} açık DNS çözümleyici bulundu")
            ScenarioState.set("s4C", state)
        
        query_type = st.selectbox("Sorgu Tipi:", ["ANY", "DNSSEC", "TXT", "MX"])
        amp_map = {"ANY": 8, "DNSSEC": 6, "TXT": 4, "MX": 2}
        
        if st.button("💣 Amplifikasyon Başlat", use_container_width=True):
            if state['resolvers'] > 0:
                state['amp_factor'] = amp_map[query_type]
                traffic = state['resolvers'] * state['amp_factor']
                state['target_load'] = min(100, state['target_load'] + traffic // 5)
                state['logs'].append(f"[SALDIRI] x{state['amp_factor']} amplifikasyon, hedef yük: %{state['target_load']}")
                
                if state['target_load'] >= 95:
                    state['success'] = True
                    state['logs'].append("[BAŞARI] 🏆 Hedef sunucu amplifikasyon ile çökertildi!")
                    st.balloons()
                
                if random.random() < 0.3:
                    state['detected'] = True
                    state['logs'].append("[TESPİT] AI saldırıyı tespit etti, çözümleyiciler kara listede!")
            else:
                state['logs'].append("[HATA] Önce açık çözümleyici bulmalısınız!")
            ScenarioState.set("s4C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("4C")
        render_attack_heatmap("4C")
        render_world_attack_map("4C")
        render_auto_pilot_button("4C", "s4C")

def render_4D():
    """4D: Kapasite Planlama"""
    state = ScenarioState.get("s4D", {
        'users': 100, 'response_time': 50, 'error_rate': 0,
        'servers': 1, 'score': 100, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📊 Performans Metrikleri")
        st.metric("Eş Zamanlı Kullanıcı", state['users'])
        st.metric("Yanıt Süresi (ms)", state['response_time'])
        st.metric("Hata Oranı", f"%{state['error_rate']}")
        st.metric("Aktif Sunucu", state['servers'])
        st.metric("Performans Puanı", state['score'])
    
    with col2:
        st.subheader("⚙️ Kapasite Yönetimi")
        
        action = st.selectbox("Aksiyon:", [
            "Sunucu Ekle (Horizontal)", 
            "Sunucu Yükselt (Vertical)",
            "Cache Etkinleştir",
            "DB Bağlantı Havuzu Optimize",
            "CDN Etkinleştir"
        ])
        
        if st.button("▶️ Uygula", use_container_width=True):
            if "Sunucu Ekle" in action:
                state['servers'] += 1
            elif "Yükselt" in action:
                state['response_time'] = max(10, state['response_time'] - 15)
            
            state['response_time'] = max(10, state['response_time'] - random.randint(5, 15))
            state['error_rate'] = max(0, state['error_rate'] - random.randint(0, 3))
            state['score'] = min(100, state['score'] + random.randint(3, 8))
            state['logs'].append(f"[OPTİMİZASYON] {action} uygulandı")
            ScenarioState.set("s4D", state)
        
        if st.button("🤖 AI Yük Testi", use_container_width=True):
            state['users'] += random.randint(50, 200)
            if state['servers'] * 100 < state['users']:
                state['response_time'] = min(500, state['response_time'] + random.randint(20, 80))
                state['error_rate'] = min(100, state['error_rate'] + random.randint(1, 10))
                state['score'] = max(0, state['score'] - 10)
            state['logs'].append(f"[TEST] {state['users']} kullanıcı simüle edildi")
            ScenarioState.set("s4D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("4D")
        render_service_dependency_graph("4D")
        render_auto_pilot_button("4D", "s4D")

def render_4E():
    """4E: Bulut Patlaması - CDN Stratejisi"""
    state = ScenarioState.get("s4E", {
        'score': 100, 'cache_hit': 60, 'latency': 50,
        'pops': 2, 'logs': [], 'regions': ['Avrupa', 'Kuzey Amerika']
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🌍 CDN Paneli")
        st.metric("Performans Puanı", state['score'])
        st.metric("Cache Hit Oranı", f"%{state['cache_hit']}")
        st.metric("Global Gecikme", f"{state['latency']} ms")
        st.metric("PoP Sayısı", state['pops'])
        
        st.subheader("📍 Aktif Bölgeler")
        for r in state['regions']:
            st.write(f"🌐 {r}")
    
    with col2:
        st.subheader("⚙️ CDN Yönetimi")
        
        new_region = st.selectbox("PoP Ekle:", ["Asya-Pasifik", "Güney Amerika", "Orta Doğu", "Afrika", "Avustralya"])
        
        if st.button("➕ PoP Ekle", use_container_width=True):
            if new_region not in state['regions']:
                state['regions'].append(new_region)
                state['pops'] += 1
                state['latency'] = max(10, state['latency'] - 15)
                state['score'] = min(100, state['score'] + 10)
                state['logs'].append(f"[CDN] {new_region} PoP'u eklendi")
        
        if st.button("⚡ Cache Optimize", use_container_width=True):
            state['cache_hit'] = min(95, state['cache_hit'] + random.randint(5, 15))
            state['latency'] = max(10, state['latency'] - 10)
            state['logs'].append("[CACHE] Önbellek kuralları optimize edildi")
        
        if st.button("🤖 AI Trafik Patlaması", use_container_width=True):
            if len(state['regions']) < 3:
                state['latency'] = min(300, state['latency'] + 50)
                state['score'] = max(0, state['score'] - 15)
                state['logs'].append("[KRİTİK] Yetersiz PoP - gecikme arttı!")
            else:
                state['logs'].append("[BAŞARILI] Trafik patlaması dağıtıldı")
            ScenarioState.set("s4E", state)
        
        ScenarioState.set("s4E", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("4E")
        render_service_dependency_graph("4E")
        render_auto_pilot_button("4E", "s4E")

# --- SEVİYE 5 TAM İNTERAKTİF SENARYOLAR ---

def render_5A():
    """5A: Sessiz Sızma - APT Keşif"""
    state = ScenarioState.get("s5A", {
        'intel': 0, 'risk': 0, 'targets_found': [],
        'tech_stack': [], 'employees': [], 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔍 Keşif Durumu")
        st.metric("Toplanan İstihbarat", state['intel'])
        st.metric("Tespit Riski", f"%{state['risk']}")
        
        risk_fig = create_cyber_gauge(state['risk'], "AI Tespit Riski", thresholds=(35, 65))
        st.plotly_chart(risk_fig, use_container_width=True)
        
        if state['targets_found']:
            st.subheader("🎯 Bulunan Hedefler")
            for t in state['targets_found']:
                st.write(f"• {t}")
    
    with col2:
        st.subheader("🕵️ OSINT Terminali")
        
        action = st.selectbox("Keşif Aksiyonu:", [
            "LinkedIn Taraması", "Github Analizi", "DNS Keşfi",
            "Shodan Taraması", "İş İlanı Analizi", "Sosyal Medya Taraması"
        ])
        
        if st.button("▶️ Keşif Yap", use_container_width=True):
            state['intel'] += random.randint(5, 20)
            state['risk'] = min(100, state['risk'] + random.randint(3, 12))
            
            findings = {
                "LinkedIn Taraması": "3 yeni çalışan profili bulundu",
                "Github Analizi": "Eski repoda .env dosyası tespit edildi",
                "DNS Keşfi": "5 alt domain keşfedildi",
                "Shodan Taraması": "Açık RDP portu bulundu",
                "İş İlanı Analizi": "Teknoloji stack'i: Python, AWS, Kubernetes",
                "Sosyal Medya Taraması": "IT yöneticisinin tatil planı öğrenildi"
            }
            
            state['logs'].append(f"[{action}] {findings[action]}")
            
            if state['risk'] > 70:
                state['logs'].append("[UYARI] AI şüpheli aktivite tespit etti!")
            
            if state['intel'] >= 80:
                state['logs'].append("[BAŞARI] ✅ Yeterli istihbarat toplandı!")
                st.balloons()
            
            ScenarioState.set("s5A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("5A")
        render_attack_vector_distribution("5A")
        render_vulnerability_matrix("5A")
        render_auto_pilot_button("5A", "s5A")

def render_5B():
    """5B: SOC Analisti - Tehdit Avı"""
    state = ScenarioState.get("s5B", {
        'score': 100, 'threats_found': 0, 'total_threats': 5,
        'false_positives': 0, 'logs': [], 'events': []
    })
    
    if not state['events']:
        for i in range(8):
            state['events'].append({
                'id': i,
                'description': random.choice([
                    'Gece yarısı admin girişi', 'Anormal PowerShell çalıştırma',
                    'Büyük veri transferi', 'Yeni servis hesabı oluşturma',
                    'Yazıcıdan dışarı bağlantı', 'Domain controller şüpheli sorgu',
                    'Saat dışı RDP bağlantısı', 'Anormal DNS sorguları'
                ]),
                'real_threat': random.random() < 0.35
            })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔍 Tehdit Avı Paneli")
        st.metric("SOC Puanı", state['score'])
        st.metric("Tespit Edilen Tehdit", f"{state['threats_found']}/{state['total_threats']}")
        st.metric("Yanlış Pozitif", state['false_positives'])
    
    with col2:
        st.subheader("📋 Olay Kuyruğu")
        
        for evt in state['events'][:6]:
            st.write(f"🔹 **{evt['description']}**")
            c1, c2 = st.columns(2)
            with c1:
                if st.button(f"✅ Tehdit #{evt['id']}", key=f"t_{evt['id']}"):
                    if evt['real_threat']:
                        state['threats_found'] += 1
                        state['score'] = min(100, state['score'] + 15)
                        state['logs'].append(f"[DOĞRU] ✅ {evt['description']} gerçek tehdit!")
                    else:
                        state['false_positives'] += 1
                        state['score'] = max(0, state['score'] - 10)
                        state['logs'].append(f"[YANLIŞ] ❌ {evt['description']} yanlış alarm!")
                    state['events'].remove(evt)
            with c2:
                if st.button(f"⏭️ Yoksay #{evt['id']}", key=f"i_{evt['id']}"):
                    if evt['real_threat']:
                        state['score'] = max(0, state['score'] - 20)
                        state['logs'].append(f"[KAÇIRILDI] 🔴 {evt['description']} atlandı!")
                    state['events'].remove(evt)
            st.markdown("---")
        
        ScenarioState.set("s5B", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("5B")
        render_attack_heatmap("5B")
        render_attack_vector_distribution("5B")
        render_incident_timeline("5B")
        render_auto_pilot_button("5B", "s5B")

def render_5C():
    """5C: Zararlı Avı - Malware Analizi"""
    state = ScenarioState.get("s5C", {
        'score': 100, 'static_done': False, 'dynamic_done': False,
        'iocs_found': [], 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔬 Analiz Durumu")
        st.metric("Analiz Puanı", state['score'])
        st.metric("Bulunan IoC", len(state['iocs_found']))
        
        if state['iocs_found']:
            st.subheader("🦠 Tespit Edilen IoC'ler")
            for ioc in state['iocs_found']:
                st.write(f"• {ioc}")
    
    with col2:
        st.subheader("🔧 Analiz Araçları")
        
        if st.button("📊 Statik Analiz", use_container_width=True):
            state['static_done'] = True
            iocs = random.sample([
                "C2: evil.darkweb.com", "MD5: a1b2c3d4e5f6",
                "Registry: HKLM\\Run\\malware", "Mutex: Global\\MalwareInst",
                "String: 'encrypt_files'", "Import: CryptEncrypt"
            ], 3)
            state['iocs_found'].extend(iocs)
            state['logs'].append("[STATİK] PE header ve string analizi tamamlandı")
        
        if st.button("🔬 Dinamik Analiz", use_container_width=True) and state['static_done']:
            state['dynamic_done'] = True
            iocs = random.sample([
                "Network: 45.67.89.123:4444", "Process: svchost.exe injection",
                "File: C:\\temp\\key.log", "DNS: update.badcdn.com"
            ], 2)
            state['iocs_found'].extend(iocs)
            state['logs'].append("[DİNAMİK] Sandbox analizi tamamlandı")
        
        if st.button("📝 Rapor Oluştur", use_container_width=True) and len(state['iocs_found']) >= 3:
            state['score'] = min(100, state['score'] + 30)
            state['logs'].append("[BAŞARI] ✅ Tehdit raporu oluşturuldu!")
            st.balloons()
        
        ScenarioState.set("s5C", state)
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("5C")
        render_attack_vector_distribution("5C")
        render_auto_pilot_button("5C", "s5C")

def render_5D():
    """5D: Yetki Yükseltme"""
    state = ScenarioState.get("s5D", {
        'access_level': 1, 'edr_risk': 0, 'techniques_found': [],
        'root_obtained': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔑 Yetki Durumu")
        levels = {1: "Kullanıcı", 2: "Power User", 3: "Local Admin", 4: "Domain Admin"}
        st.metric("Mevcut Yetki", levels.get(state['access_level'], 'Unknown'))
        
        edr_fig = create_cyber_gauge(state['edr_risk'], "EDR Tespit Riski", thresholds=(35, 65))
        st.plotly_chart(edr_fig, use_container_width=True)
    
    with col2:
        st.subheader("⬆️ Yetki Yükseltme")
        
        techniques = {
            "SUID Binary": 0.7, "Sudo Yanlış Yapılandırma": 0.6,
            "Kernel Exploit": 0.4, "Token Manipülasyonu": 0.5,
            "DLL Hijacking": 0.55, "Servis Yanlış Yapılandırma": 0.65
        }
        
        selected = st.selectbox("Teknik seç:", list(techniques.keys()))
        
        if st.button("⬆️ Yükselt", use_container_width=True):
            if random.random() < techniques[selected]:
                state['access_level'] = min(4, state['access_level'] + 1)
                state['logs'].append(f"[BAŞARI] {selected} ile yetki yükseltildi!")
                if state['access_level'] >= 4:
                    state['root_obtained'] = True
                    state['logs'].append("[BAŞARI] 🏆 Domain Admin yetkisi alındı!")
                    st.balloons()
            else:
                state['edr_risk'] = min(100, state['edr_risk'] + 25)
                state['logs'].append(f"[BAŞARISIZ] {selected} denemesi EDR tarafından tespit edildi!")
            
            ScenarioState.set("s5D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("5D")
        render_attack_vector_distribution("5D")
        render_vulnerability_matrix("5D")
        render_auto_pilot_button("5D", "s5D")

def render_5E():
    """5E: Log Temizleme - Anti-Forensic"""
    state = ScenarioState.get("s5E", {
        'score': 100, 'forensic_risk': 0, 'logs_cleaned': 0,
        'detected': False, 'actions': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🧹 Temizlik Durumu")
        st.metric("Gizlilik Puanı", state['score'])
        st.metric("Temizlenen Log", state['logs_cleaned'])
        
        risk_fig = create_cyber_gauge(state['forensic_risk'], "Forensic Tespit Riski", thresholds=(30, 60))
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🛠️ Anti-Forensic Araçları")
        
        action = st.selectbox("Teknik:", [
            "Shell History Temizle", "Event Log Sil", 
            "Timestamp Değiştir", "Ağ Logu Karart",
            "Güvenli Dosya Silme", "Registry Temizle"
        ])
        
        if st.button("🧹 Uygula", use_container_width=True):
            if action not in state['actions']:
                state['actions'].append(action)
                state['logs_cleaned'] += 1
                state['forensic_risk'] = min(100, state['forensic_risk'] + random.randint(5, 15))
                state['score'] = min(100, state['score'] + 5)
                state['logs'].append(f"[TEMİZLİK] {action} uygulandı")
            
            if len(state['actions']) > 5:
                state['forensic_risk'] = min(100, state['forensic_risk'] + 30)
                state['logs'].append("[UYARI] Çok fazla temizlik, tutarsızlık yaratıyor!")
            
            ScenarioState.set("s5E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("5E")
        render_attack_vector_distribution("5E")
        render_auto_pilot_button("5E", "s5E")

# --- SEVİYE 6 TAM İNTERAKTİF SENARYOLAR ---

def render_6A():
    """6A: APT Operatörü - Tam Saldırı Zinciri"""
    state = ScenarioState.get("s6A", {
        'phase': 0, 'risk': 0, 'logs': [],
        'phases_complete': {'Keşif': False, 'Silahlanma': False, 'Teslimat': False,
                           'İstismar': False, 'Kurulum': False, 'C2': False, 'Hedef': False}
    })
    
    phases_list = list(state['phases_complete'].keys())
    phase_actions = {
        'Keşif': ['Pasif OSINT', 'Aktif Tarama', 'Sosyal Mühendislik'],
        'Silahlanma': ['Özel Malware', 'Açık Kaynak Araç', 'Zero-Day'],
        'Teslimat': ['Spear-Phishing', 'Watering Hole', 'USB Drop'],
        'İstismar': ['SQL Injection', 'RCE Exploit', 'Client-Side'],
        'Kurulum': ['Registry Persistence', 'Scheduled Task', 'WMI Event'],
        'C2': ['HTTPS Beacon', 'DNS Tunneling', 'Social Media C2'],
        'Hedef': ['Veri Sızdırma', 'Sabotaj', 'Fidye']
    }
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("☠️ Kill Chain")
        kill_fig = create_kill_chain(state['phases_complete'])
        st.plotly_chart(kill_fig, use_container_width=True)
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🎯 Operasyon Terminali")
        
        current_phase = phases_list[state['phase']] if state['phase'] < 7 else "Tamamlandı"
        st.info(f"**Mevcut Aşama:** {current_phase}")
        
        if state['phase'] < 7:
            phase_name = phases_list[state['phase']]
            actions = phase_actions[phase_name]
            selected_action = st.selectbox(f"{phase_name} için teknik:", actions)
            
            if st.button("▶️ Uygula", use_container_width=True):
                success_chance = 0.7 if state['risk'] < 40 else 0.5 if state['risk'] < 70 else 0.3
                
                if random.random() < success_chance:
                    state['phases_complete'][phase_name] = True
                    state['phase'] += 1
                    state['logs'].append(f"[BAŞARI] ✅ {phase_name}: {selected_action}")
                    
                    if state['phase'] >= 7:
                        state['logs'].append("[ZAFER] 🏆 Tüm kill chain tamamlandı!")
                        st.balloons()
                else:
                    state['risk'] = min(100, state['risk'] + 20)
                    state['logs'].append(f"[TESPİT] ⚠️ {selected_action} AI tarafından tespit edildi!")
            
            ScenarioState.set("s6A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("6A")
        render_attack_heatmap("6A")
        render_incident_timeline("6A")
        render_world_attack_map("6A")
        render_auto_pilot_button("6A", "s6A")

def render_6B():
    """6B: Tehdit Avcısı - APT Müdahale"""
    state = ScenarioState.get("s6B", {
        'score': 100, 'apt_phase': 0, 'detected_phases': [],
        'logs': [], 'contained': False
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🛡️ Savunma Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("APT Aşaması", state['apt_phase'])
        
        phases = {'Keşif': state['apt_phase']>=0, 'Teslimat': state['apt_phase']>=1,
                  'İstismar': state['apt_phase']>=2, 'Kurulum': state['apt_phase']>=3,
                  'C2': state['apt_phase']>=4, 'Sızdırma': state['apt_phase']>=5}
        kill_fig = create_kill_chain(phases)
        st.plotly_chart(kill_fig, use_container_width=True)
    
    with col2:
        st.subheader("🔍 Müdahale")
        
        actions = ["Log Analizi", "Endpoint Taraması", "Ağ İzleme", "Tehdit İstihbaratı", "İzolasyon"]
        selected = st.selectbox("Müdahale:", actions)
        
        if st.button("▶️ Uygula", use_container_width=True):
            if selected == "İzolasyon" and state['apt_phase'] >= 2:
                state['contained'] = True
                state['score'] = min(100, state['score'] + 30)
                state['logs'].append("[BAŞARI] ✅ APT izole edildi!")
                st.balloons()
            elif selected in state['detected_phases']:
                state['logs'].append("[TEKRAR] Bu teknik zaten kullanıldı")
            else:
                state['detected_phases'].append(selected)
                state['apt_phase'] = max(0, state['apt_phase'] - random.randint(0, 1))
                state['score'] = min(100, state['score'] + 10)
                state['logs'].append(f"[MÜDAHALE] {selected} uygulandı, APT geriledi")
            
            if not state['contained'] and random.random() < 0.3:
                state['apt_phase'] += 1
                state['score'] = max(0, state['score'] - 20)
                state['logs'].append("[APT] Saldırgan ilerledi!")
            
            ScenarioState.set("s6B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("6B")
        render_attack_heatmap("6B")
        render_incident_timeline("6B")
        render_world_attack_map("6B")
        render_auto_pilot_button("6B", "s6B")

def render_6C():
    """6C: Yanal Dans - Lateral Movement"""
    state = ScenarioState.get("s6C", {
        'position': 'Workstation-1', 'target': 'Domain-Controller',
        'path': ['Workstation-1', 'File-Server', 'DB-Server', 'Domain-Controller'],
        'current_step': 0, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🗺️ Ağ Haritası")
        devices = [
            {'id': 'ws1', 'name': 'Workstation-1', 'type': 'workstation', 'ip': '10.0.1.50'},
            {'id': 'fs', 'name': 'File-Server', 'type': 'server', 'ip': '10.0.2.10'},
            {'id': 'db', 'name': 'DB-Server', 'type': 'database', 'ip': '10.0.3.20'},
            {'id': 'dc', 'name': 'Domain-Controller', 'type': 'server', 'ip': '10.0.4.1'}
        ]
        edges = [('ws1', 'fs'), ('fs', 'db'), ('db', 'dc')]
        compromised = state['path'][:state['current_step']+1]
        
        fig = create_advanced_network_graph(devices, edges, compromised_nodes=compromised,
                                           highlight_nodes=['dc'])
        st.plotly_chart(fig, use_container_width=True)
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🦶 Yanal Hareket")
        st.info(f"**Pozisyon:** {state['position']} → **Hedef:** {state['target']}")
        
        techniques = ["Pass-the-Hash", "PsExec", "WMI", "SSH Pivoting", "RDP"]
        selected = st.selectbox("Teknik:", techniques)
        
        if st.button("➡️ Hareket Et", use_container_width=True):
            if state['current_step'] < len(state['path']) - 1:
                success = random.random() < (0.8 - state['risk']/100)
                if success:
                    state['current_step'] += 1
                    state['position'] = state['path'][state['current_step']]
                    state['logs'].append(f"[HAREKET] {selected} ile {state['position']}'a geçildi")
                    if state['position'] == state['target']:
                        state['logs'].append("[BAŞARI] 🏆 Domain Controller'a ulaşıldı!")
                        st.balloons()
                else:
                    state['risk'] = min(100, state['risk'] + 25)
                    state['logs'].append(f"[TESPİT] {selected} AI tarafından yakalandı!")
            
            ScenarioState.set("s6C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("6C")
        render_service_dependency_graph("6C")
        render_auto_pilot_button("6C", "s6C")

def render_6D():
    """6D: Veri Sızdırma - Data Exfiltration"""
    state = ScenarioState.get("s6D", {
        'data_total': 500, 'data_exfiltrated': 0, 'dlp_risk': 0,
        'technique': None, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📤 Sızdırma Durumu")
        st.metric("Toplam Veri", f"{state['data_total']} MB")
        st.metric("Sızdırılan", f"{state['data_exfiltrated']} MB")
        
        progress = state['data_exfiltrated'] / state['data_total']
        st.progress(progress)
        
        dlp_fig = create_cyber_gauge(state['dlp_risk'], "DLP Tespit Riski", thresholds=(40, 70))
        st.plotly_chart(dlp_fig, use_container_width=True)
    
    with col2:
        st.subheader("🔓 Sızdırma Teknikleri")
        
        technique = st.selectbox("Yöntem:", [
            "HTTPS Upload", "DNS Tünelleme", "E-posta Eki",
            "Steganografi", "Parçalı Transfer", "ICMP Tünel"
        ])
        
        speed_map = {"HTTPS Upload": 40, "DNS Tünelleme": 15, "E-posta Eki": 25,
                     "Steganografi": 10, "Parçalı Transfer": 20, "ICMP Tünel": 30}
        risk_map = {"HTTPS Upload": 10, "DNS Tünelleme": 25, "E-posta Eki": 15,
                    "Steganografi": 5, "Parçalı Transfer": 20, "ICMP Tünel": 30}
        
        if st.button("📤 Sızdır", use_container_width=True):
            transferred = speed_map[technique]
            state['data_exfiltrated'] = min(state['data_total'], state['data_exfiltrated'] + transferred)
            state['dlp_risk'] = min(100, state['dlp_risk'] + risk_map[technique])
            
            state['logs'].append(f"[SIZDIRMA] {technique}: {transferred} MB (Toplam: {state['data_exfiltrated']} MB)")
            
            if state['data_exfiltrated'] >= state['data_total']:
                state['logs'].append("[BAŞARI] 🏆 Tüm veri sızdırıldı!")
                st.balloons()
            
            if state['dlp_risk'] >= 90:
                state['logs'].append("[ALARM] 🚨 DLP sizi tespit etti!")
            
            ScenarioState.set("s6D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("6D")
        render_auto_pilot_button("6D", "s6D")
        
def render_6E():
    """6E: Son Kale - Kritik Altyapı Savunması"""
    state = ScenarioState.get("s6E", {
        'score': 100, 'ot_security': 80, 'it_security': 70,
        'process_stable': True, 'logs': [], 'alerts': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🏭 OT/IT Güvenlik Paneli")
        st.metric("Savunma Puanı", state['score'])
        st.metric("OT Güvenlik", f"%{state['ot_security']}")
        st.metric("IT Güvenlik", f"%{state['it_security']}")
        
        if state['process_stable']:
            st.success("✅ Proses stabil")
        else:
            st.error("⚠️ Proses anormal!")
    
    with col2:
        st.subheader("🛡️ Kritik Altyapı Müdahale")
        
        action = st.selectbox("Müdahale:", [
            "OT Trafik İzleme", "PLC Güvenlik Kontrolü",
            "IT-OT Gateway Güçlendirme", "Fiziksel Güvenlik",
            "Acil Durum Protokolü"
        ])
        
        if st.button("▶️ Uygula", use_container_width=True):
            state['ot_security'] = min(100, state['ot_security'] + random.randint(3, 10))
            state['it_security'] = min(100, state['it_security'] + random.randint(3, 10))
            state['score'] = min(100, state['score'] + 5)
            state['logs'].append(f"[MÜDAHALE] {action} uygulandı")
            ScenarioState.set("s6E", state)
        
        if st.button("🤖 APT Saldırı Dene", use_container_width=True):
            if state['ot_security'] < 50:
                state['process_stable'] = False
                state['score'] = max(0, state['score'] - 30)
                state['logs'].append("[KRİTİK] 🔴 OT ağına sızıldı! Proses etkilendi!")
            else:
                state['logs'].append("[ENGELLENDİ] ✅ APT saldırısı OT'ye ulaşamadı")
            ScenarioState.set("s6E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("6E")
        render_service_dependency_graph("6E")
        render_auto_pilot_button("6E", "s6E")

# ============================================
# SENARYO YÖNLENDİRİCİ GÜNCELLEMESİ
# ============================================

SCENARIO_RENDERERS.update({
    "4A": render_4A, "4B": render_4B, "4C": render_4C, "4D": render_4D, "4E": render_4E,
    "5A": render_5A, "5B": render_5B, "5C": render_5C, "5D": render_5D, "5E": render_5E,
    "6A": render_6A, "6B": render_6B, "6C": render_6C, "6D": render_6D, "6E": render_6E,
})

# ============================================
# PARÇA 3: SEVİYE 7-8-9-10 (20 SENARYO) - FİNAL
# ============================================

# --- SEVİYE 7 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["7A"] = {
    "title": "7A: SQLi Ustası - Veritabanı Saldırıları",
    "role_human": "Saldırgan",
    "role_ai": "Veritabanı Güvenlik AI",
    "type": "human_attack",
    "desc": """
Veritabanı saldırıları, web güvenliğinin en kritik alanlarından biridir ve bu senaryo size SQL enjeksiyon sanatının tüm inceliklerini öğretmek için tasarlanmıştır. Kendinizi bir veritabanı saldırganı olarak konumlandırdığınız bu ortamda, bir e-ticaret platformunun MySQL veritabanına sızmaya çalışıyorsunuz. AI savunmacı, sorguları analiz eden, anormal desenleri tespit eden ve şüpheli istekleri engelleyen gelişmiş bir veritabanı güvenlik duvarıdır. Elinizde klasik SQL enjeksiyonu, kör SQL enjeksiyonu, zaman tabanlı sorgular, UNION tabanlı saldırılar, hata tabanlı sızdırma ve out-of-band SQL enjeksiyonu gibi çeşitli teknikler bulunur. AI, her başarısız denemenizden sonra savunma parametrelerini günceller; bu nedenle aynı tekniği tekrar kullanmak başarısız olur. Veritabanı şemasını keşfetmek için information_schema tablolarını sorgulayabilir, kullanıcı tablosundaki hash'lenmiş şifreleri çekebilir ve admin paneline erişmek için oturum çerezlerini manipüle edebilirsiniz. Görsel arayüzde veritabanı şeması, çalıştırdığınız sorguların sonuçları ve AI'ın tespit risk seviyesi canlı olarak gösterilir. Başarı, admin şifresini kırarak yönetici paneline erişmek ve tüm müşteri verilerini dışa aktarmakla ölçülür. Bu senaryo, SQL dilinin derinlemesine kullanımını, veritabanı güvenlik mekanizmalarını, sorgu optimizasyonu ile gizlilik arasındaki dengeyi ve modern veritabanı savunma sistemlerinin nasıl çalıştığını kapsamlı şekilde öğretir. Her sorgunuzun bir iz bıraktığını ve AI'ın bu izleri sürekli takip ettiğini unutmayın.
"""
}
ALL_SCENARIOS["7B"] = {
    "title": "7B: WAF Yöneticisi - Web Savunma",
    "role_human": "Savunmacı",
    "role_ai": "Otomatik Tarayıcı AI",
    "type": "human_defend",
    "desc": """
Web uygulamalarının korunmasında kritik rol oynayan WAF yönetimi, bu senaryonun ana odağıdır. Bir web güvenlik mühendisi olarak, şirketinizin web uygulamasını sürekli tarayan ve yeni zafiyetler keşfetmeye çalışan AI kontrollü bir güvenlik tarayıcısına karşı savunma yapıyorsunuz. AI tarayıcı, OWASP Top 10 zafiyetlerini sırayla test eder: SQL enjeksiyonu, XSS, CSRF, güvenlik yanlış yapılandırmaları, hassas veri ifşası, kimlik doğrulama hataları ve daha fazlası. Elinizde ModSecurity tabanlı bir WAF, özel kural yazma arayüzü, sanal yama (virtual patching) aracı ve trafik analiz panosu bulunur. Göreviniz, AI'ın her saldırı girişimini tespit etmek, uygun WAF kurallarını yazmak ve uygulamanın meşru kullanıcılarını etkilemeden güvenliği sağlamaktır. Yanlış yapılandırılmış bir kural, gerçek kullanıcıları engelleyebilir; çok gevşek bir kural ise saldırıya açık kapı bırakır. AI tarayıcı, WAF kurallarınızı öğrenmeye ve atlatmaya çalışır; bu nedenle kurallarınızı sürekli güncellemeli ve yeni saldırı vektörlerine karşı proaktif olmalısınız. Başarı puanınız; engellenen saldırı sayısı, yanlış pozitif oranı, kural yazma hızı ve uygulama performansına etkiye göre hesaplanır. Bu senaryo, WAF yönetiminin inceliklerini, kural yazma sanatını, yanlış pozitif/negatif dengesini ve savunma derinliği stratejilerini profesyonel seviyede öğretir.
"""
}
ALL_SCENARIOS["7C"] = {
    "title": "7C: XSS Avcısı - Client-Side Saldırılar",
    "role_human": "Saldırgan",
    "role_ai": "Content Security Policy AI",
    "type": "human_attack",
    "desc": """
Cross-Site Scripting (XSS), istemci tarafı saldırılarının en yaygın ve tehlikeli türlerinden biridir. Bu senaryoda, bir sosyal medya platformundaki XSS zafiyetlerini bularak kullanıcı oturumlarını ele geçirmeye çalışıyorsunuz. AI savunmacı, Content Security Policy (CSP) başlıklarını dinamik olarak yöneten, input sanitization yapan ve DOM manipülasyonlarını izleyen gelişmiş bir güvenlik sistemidir. Elinizde reflected XSS, stored XSS, DOM-based XSS, blind XSS ve mutation XSS gibi farklı saldırı vektörleri bulunur. Ayrıca CSP bypass teknikleri (JSONP, script gadgets, DOM clobbering), HTML encoding atlatma ve polyglot payload'lar kullanabilirsiniz. Hedef, bir admin kullanıcısının oturum çerezini çalarak platformun yönetim paneline erişmektir. Görsel arayüzde DOM ağacı, CSP politika analizi, payload test konsolu ve çalınan oturum bilgileri gösterilir. AI, her başarılı XSS girişiminden sonra CSP politikasını sıkılaştırır; bu nedenle sürekli yeni bypass teknikleri geliştirmelisiniz. Başarı, admin oturumunu ele geçirip platform üzerinde tam yetki sahibi olmakla ölçülür. Bu senaryo, XSS zafiyetlerinin derinlemesine anlaşılmasını, CSP mekanizmasının çalışma prensiplerini, tarayıcı güvenlik modellerini ve modern web güvenliği savunmalarını atlatma tekniklerini kapsamlı şekilde öğretir.
"""
}
ALL_SCENARIOS["7D"] = {
    "title": "7D: Komut Enjeksiyonu - OS Command Injection",
    "role_human": "Saldırgan",
    "role_ai": "Sistem Güvenlik AI",
    "type": "human_attack",
    "desc": """
Komut enjeksiyonu saldırıları, bir web uygulaması üzerinden işletim sistemi komutlarının çalıştırılmasını sağlayan kritik güvenlik açıklarıdır. Bu senaryoda, bir ağ yönetim arayüzündeki komut enjeksiyonu zafiyetini kullanarak hedef sunucuda tam kontrol sağlamaya çalışıyorsunuz. AI savunmacı, sistem çağrılarını izleyen, shell metakarakterlerini filtreleyen ve anormal proses davranışlarını tespit eden bir host tabanlı güvenlik sistemidir. Elinizde blind command injection, out-of-band exfiltration, time-based detection, file upload ile komut çalıştırma ve reverse shell bağlantıları gibi teknikler bulunur. AI, yaygın shell metakarakterlerini (;, |, &, &&, ||, $(), ``) filtreler; ancak daha az bilinen alternatifleri (newline injection, environment variable expansion, IFS manipulation) deneyerek filtreleri atlatabilirsiniz. Sunucuda sınırlı yetkilerle başlar, privilege escalation yaparak root yetkisine ulaşmaya çalışırsınız. Görsel arayüzde hedef sistemin dosya yapısı, çalışan prosesler, ağ bağlantıları ve AI'ın tespit risk göstergesi canlı olarak gösterilir. Başarı, reverse shell bağlantısı kurarak hedef sistemin tam kontrolünü ele geçirmekle ölçülür. Bu senaryo, işletim sistemi güvenliğini, shell programlamayı, input validasyonunun önemini ve host tabanlı güvenlik sistemlerinin çalışma prensiplerini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["7E"] = {
    "title": "7E: LDAP Savaşları - Dizin Servisi Saldırıları",
    "role_human": "Saldırgan",
    "role_ai": "Active Directory AI",
    "type": "human_attack",
    "desc": """
LDAP enjeksiyonu ve Active Directory saldırıları, kurumsal ağların bel kemiğini hedef alan sofistike saldırı vektörleridir. Bu senaryoda, bir kurumsal portaldaki LDAP enjeksiyonu zafiyetini kullanarak Active Directory'ye sızmaya çalışıyorsunuz. AI savunmacı, LDAP sorgularını analiz eden, anormal bağlanma desenlerini tespit eden ve şüpheli hesapları izole eden bir AD güvenlik sistemidir. Elinizde LDAP enjeksiyonu (AND/OR injection, blind LDAP injection), Kerberoasting, AS-REP Roasting, DCSync ve Golden Ticket saldırıları gibi ileri teknikler bulunur. İlk aşamada LDAP enjeksiyonu ile kullanıcı bilgilerini sızdırabilir, grup üyeliklerini keşfedebilir ve domain yapısını haritalandırabilirsiniz. Ardından Kerberoasting ile servis hesabı şifrelerini kırabilir, yanal hareketle yetki yükseltebilir ve son aşamada domain controller'ı tamamen ele geçirebilirsiniz. Görsel arayüzde AD orman yapısı, kullanıcı/grup hiyerarşisi, Kerberos biletleri ve AI'ın alarm seviyesi gösterilir. Başarı, domain admin yetkisine ulaşıp NTDS.dit dosyasını ele geçirmekle ölçülür. Bu senaryo, LDAP protokolünün iç yapısını, Active Directory güvenlik mimarisini, Kerberos kimlik doğrulamasının zafiyetlerini ve kurumsal ağ güvenliğinin en kritik bileşenlerini kapsamlı şekilde öğretir.
"""
}

# --- SEVİYE 8 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["8A"] = {
    "title": "8A: Debugger - Tersine Mühendislik",
    "role_human": "Saldırgan",
    "role_ai": "Anti-Tamper AI",
    "type": "human_attack",
    "desc": """
Tersine mühendislik, yazılım güvenliğinin hem en zor hem de en büyüleyici alanlarından biridir. Bu senaryoda, şüpheli bir binary dosyayı analiz ederek içindeki gizli algoritmayı ve koruma mekanizmalarını çözmeye çalışıyorsunuz. AI savunmacı, anti-debugging, anti-disassembly, anti-VM ve kod şifreleme gibi çeşitli koruma teknikleriyle donatılmış bir anti-tamper sistemidir. Elinizde disassembler (IDA Pro benzeri), debugger (x64dbg benzeri), hex editor, string analyzer ve deobfuscation araçları bulunur. AI, debugger tespit ettiğinde yanlış yönlendirme kodları çalıştırır, breakpoint'leri tespit eder ve kendini modifiye eden kod parçacıkları kullanır. İlk aşamada statik analiz yapmalı, import edilen kütüphaneleri incelemeli ve strings komutuyla ipucu aramalısınız. Ardından dinamik analize geçerek programın akışını adım adım takip etmeli, kritik fonksiyonları belirlemeli ve koruma mekanizmalarını bypass etmelisiniz. Görsel arayüzde disassembly görünümü, register değerleri, stack durumu ve memory haritası gösterilir. Başarı, binary'nin içindeki şifreleme anahtarını veya gizli algoritmayı ortaya çıkarmakla ölçülür. Bu senaryo, assembly dilini, işletim sistemi iç yapısını, debugger kullanımını, anti-reverse engineering tekniklerini ve yazılım koruma mekanizmalarını profesyonel seviyede öğretir.
"""
}
ALL_SCENARIOS["8B"] = {
    "title": "8B: Malware Analisti - Zararlı Yazılım İnceleme",
    "role_human": "Savunmacı",
    "role_ai": "Evader Malware AI",
    "type": "human_defend",
    "desc": """
Profesyonel malware analizi, siber güvenliğin en teknik ve kritik alanlarından biridir. Bu senaryoda, kurum ağında tespit edilen gelişmiş bir zararlı yazılım örneğini analiz eden bir malware araştırmacısı rolündesiniz. AI kontrollü malware, sandbox tespiti, anti-VM, anti-debugging, kod şifreleme ve zaman gecikmeli tetikleme gibi ileri kaçınma teknikleri kullanır. Elinizde statik analiz araçları (PE analyzer, YARA kural yazıcı, deobfuscator), dinamik analiz ortamı (sandbox, process monitor, network capture) ve forensic araçları (memory dumper, registry analyzer) bulunur. Göreviniz, malware'in tam davranış profilini çıkarmak, C2 iletişim protokolünü deşifre etmek, kalıcılık mekanizmasını tespit etmek ve IoC'leri (Indicators of Compromise) belirlemektir. AI malware, analiz edildiğini fark ettiğinde uyku moduna geçer, sahte ağ trafiği oluşturur veya kendini imha eder. Bu nedenle analiz ortamınızı dikkatli yapılandırmalı ve malware'in savunmalarını aşmak için yaratıcı teknikler kullanmalısınız. Başarı puanınız; tespit edilen IoC sayısı, C2 sunucusunun deşifre edilmesi, malware ailesinin doğru tanımlanması ve üretilen tehdit raporunun kalitesine göre hesaplanır. Bu senaryo, malware analizi metodolojilerini, tersine mühendislik becerilerini, tehdit istihbaratı üretimini ve zararlı yazılım davranış analizini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["8C"] = {
    "title": "8C: Unpacking - Paket Açma Sanatı",
    "role_human": "Saldırgan",
    "role_ai": "Packer Koruma AI",
    "type": "human_attack",
    "desc": """
Yazılım paketleyiciler (packers), hem meşru yazılım koruması hem de zararlı yazılım gizleme amacıyla kullanılan güçlü araçlardır. Bu senaryoda, özel bir packer ile korunmuş bir binary'yi unpack ederek içindeki orijinal kodu ortaya çıkarmaya çalışıyorsunuz. AI savunmacı, çok katmanlı şifreleme, anti-unpacking hileleri, IAT (Import Address Table) gizleme ve dinamik kod çözme gibi gelişmiş koruma teknikleri kullanır. Elinizde PE analiz araçları, memory dumper, import reconstructor, entropy analyzer ve özel unpacking script'leri bulunur. Packer'ın çalışma mantığını anlamalı, OEP'yi (Original Entry Point) bulmalı, IAT'yi rekonstrükte etmeli ve dump edilen memory'den çalışabilir bir binary oluşturmalısınız. AI, farklı katmanlarda farklı şifreleme algoritmaları kullanır; her katmanı çözdüğünüzde yeni bir koruma mekanizmasıyla karşılaşırsınız. Görsel arayüzde entropi grafiği, section analizi, import/export tablosu ve memory haritası gösterilir. Başarı, tüm koruma katmanlarını aşarak orijinal executable'ı elde etmekle ölçülür. Bu senaryo, PE/ELF dosya formatlarını, packer teknolojilerini, bellek forensiğini, şifreleme algoritmalarının pratik uygulamalarını ve ileri seviye tersine mühendislik tekniklerini kapsamlı şekilde öğretir.
"""
}
ALL_SCENARIOS["8D"] = {
    "title": "8D: Firma Koruması - Secure Boot Analizi",
    "role_human": "Savunmacı",
    "role_ai": "Firmware Rootkit AI",
    "type": "human_defend",
    "desc": """
Firmware seviyesindeki saldırılar, işletim sisteminin altında çalıştıkları için tespit edilmeleri son derece zordur. Bu senaryoda, bir IoT cihazının firmware'ine bulaşmış bir rootkit'i tespit etmeye ve temizlemeye çalışan bir firmware güvenlik araştırmacısı rolündesiniz. AI kontrollü rootkit, UEFI/BIOS seviyesinde çalışır, Secure Boot'u atlatır ve işletim sistemine yansıyan tüm göstergeleri manipüle eder. Elinizde firmware dumper, SPI flash programlayıcı, binary diffing araçları, entropy analyzer ve forensic toolkit bulunur. Göreviniz, şüpheli firmware imajını analiz etmek, orijinal firmware ile karşılaştırmak, rootkit'in bulaşma mekanizmasını tespit etmek ve temizleme prosedürünü geliştirmektir. AI rootkit, firmware'in boş alanlarına gizlenir, boot sürecinde kendini yükler ve kernel seviyesinde çalışan tespit araçlarını yanıltmak için sistem çağrılarını hook'lar. Başarı puanınız; rootkit'in tam olarak tespit edilmesi, bulaşma vektörünün belirlenmesi, temizleme prosedürünün başarısı ve cihazın güvenli şekilde geri yüklenmesine göre hesaplanır. Bu senaryo, firmware güvenliğini, boot süreci güvenliğini, low-level sistem programlamayı ve donanım seviyesindeki güvenlik tehditlerini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["8E"] = {
    "title": "8E: Rootkit Avı - Kernel Modu Analizi",
    "role_human": "Savunmacı",
    "role_ai": "Kernel Rootkit AI",
    "type": "human_defend",
    "desc": """
Kernel seviyesindeki rootkit'ler, işletim sisteminin en derin katmanlarında çalışarak maksimum gizlilik ve yetki sağlar. Bu senaryoda, bir Linux sunucusuna bulaşmış kernel modülü rootkit'ini tespit etmeye çalışan bir sistem güvenlik mühendisi rolündesiniz. AI kontrollü rootkit, sistem çağrı tablosunu (syscall table) hook'lar, dosya sistemini manipüle eder, prosesleri gizler ve ağ trafiğini filtreler. Elinizde kernel debugger, memory forensics araçları (Volatility benzeri), syscall table analyzer, hidden process detector ve kernel module analyzer bulunur. Göreviniz, rootkit'in varlığını kanıtlamak, hangi sistem çağrılarının hook'landığını tespit etmek, gizlenen prosesleri ve dosyaları ortaya çıkarmak ve rootkit'i sistemden temizlemektir. AI rootkit, tespit araçlarının çalıştığını fark ettiğinde kendini daha da gizler veya agresif karşı önlemler alır. Bu nedenle analizinizi mümkün olduğunca düşük profilli yapmalı, memory dump'ı harici bir sistemde analiz etmeli ve rootkit'in savunma mekanizmalarını tetiklememelisiniz. Başarı, rootkit'in tüm bileşenlerini tespit edip sistemi temizlemek ve rootkit'in bulaşma vektörünü belirlemekle ölçülür. Bu senaryo, işletim sistemi kernel mimarisini, sistem programlamayı, memory forensiği ve kernel seviyesinde güvenlik analizini profesyonel seviyede öğretir.
"""
}

# --- SEVİYE 9 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["9A"] = {
    "title": "9A: Phishing Kampanyası - Oltalama Saldırısı",
    "role_human": "Saldırgan",
    "role_ai": "E-posta Güvenlik AI",
    "type": "human_attack",
    "desc": """
Sosyal mühendislik saldırılarının en yaygın türü olan phishing, teknik savunmaları aşmak için insan psikolojisini hedef alır. Bu senaryoda, bir şirkete karşı kapsamlı bir phishing kampanyası düzenleyen bir saldırgan rolündesiniz. AI savunmacı, e-posta başlıklarını analiz eden, bağlantıları tarayan, ek dosyaları sandbox'ta çalıştıran ve doğal dil işleme (NLP) ile şüpheli içerikleri tespit eden gelişmiş bir e-posta güvenlik sistemidir. Göreviniz, hedef şirketin çalışanlarına, onların güvenini kazanacak ve AI filtreleri aşacak inandırıcı e-postalar hazırlamaktır. Elinizde hedef profil bilgileri (LinkedIn, şirket web sitesi, sosyal medya), e-posta şablonları, sahte login sayfaları ve domain spoofing teknikleri bulunur. AI, gönderici itibarını, DKIM/SPF/DMARC kayıtlarını, bağlantı hedeflerinin reputation skorunu ve mesaj içeriğinin duygusal manipülasyon seviyesini değerlendirir. Çok agresif veya çok jenerik mesajlar hemen tespit edilir. Başarılı bir phishing için hedefin ilgi alanlarına uygun, aciliyet veya merak uyandıran, kurumsal dile uygun ve teknik olarak temiz görünen bir mesaj hazırlamalısınız. Başarı, belirli sayıda çalışanın kimlik bilgilerini ele geçirmekle ölçülür. Bu senaryo, sosyal mühendislik prensiplerini, e-posta güvenlik protokollerini, NLP tabanlı tespit sistemlerini ve insan psikolojisinin siber güvenlikteki rolünü derinlemesine öğretir.
"""
}
ALL_SCENARIOS["9B"] = {
    "title": "9B: Farkındalık Eğitmeni - Güvenlik Kültürü",
    "role_human": "Savunmacı",
    "role_ai": "Sosyal Mühendis AI",
    "type": "human_defend",
    "desc": """
Teknik önlemler ne kadar güçlü olursa olsun, insan faktörü her zaman en zayıf halka olarak kalır. Bu senaryoda, bir şirketin güvenlik farkındalığı yöneticisi olarak çalışanları eğitmek ve sosyal mühendislik saldırılarına karşı dirençli bir kurum kültürü oluşturmakla görevlisiniz. AI kontrollü sosyal mühendis, sürekli olarak yeni ve yaratıcı saldırı senaryoları üretir: telefonla arayarak bilgi toplama (vishing), SMS ile kimlik avı (smishing), fiziksel ortamda tailgating, USB baiting ve sahte IT destek çağrıları. Elinizde çalışan eğitim modülleri, simülasyon test araçları, güvenlik farkındalığı ölçüm metrikleri ve olay raporlama platformu bulunur. Göreviniz, hangi departmanların hangi saldırı türlerine karşı daha savunmasız olduğunu belirlemek, hedefli eğitim programları hazırlamak ve güvenlik kültürünü ölçülebilir şekilde iyileştirmektir. AI, başarısız saldırılarından ders çıkararak taktiklerini sürekli günceller; bu nedenle eğitim programlarınız da dinamik olmalıdır. Başarı puanınız; çalışanların phishing tıklama oranındaki düşüş, olay raporlama hızındaki artış, güvenlik eğitimi tamamlama oranı ve simülasyon testlerindeki başarı yüzdesine göre hesaplanır. Bu senaryo, güvenlik farkındalığı programlarının tasarımını, yetişkin eğitimi prensiplerini, davranış değişikliği psikolojisini ve kurumsal güvenlik kültürü oluşturma stratejilerini öğretir.
"""
}
ALL_SCENARIOS["9C"] = {
    "title": "9C: Fiziksel Sızma - Facility Penetration",
    "role_human": "Saldırgan",
    "role_ai": "Fiziksel Güvenlik AI",
    "type": "human_attack",
    "desc": """
Siber güvenlik sadece dijital dünyayla sınırlı değildir; fiziksel güvenlik de aynı derecede kritiktir. Bu senaryoda, bir veri merkezine fiziksel olarak sızmaya çalışan bir sızma test uzmanı rolündesiniz. AI savunmacı, güvenlik kameralarını, kartlı geçiş sistemlerini, biyometrik doğrulamayı, hareket sensörlerini ve personel davranış analizini entegre eden kapsamlı bir fiziksel güvenlik sistemidir. Göreviniz, sosyal mühendislik teknikleri kullanarak güvenlik personelini atlatmak, fiziksel bariyerleri aşmak ve veri merkezinin kritik alanlarına erişmektir. Elinizde sahte kimlik kartı, üniforma, clipboard, teknik jargon bilgisi ve çeşitli dikkat dağıtma teknikleri bulunur. AI, yüz ifadelerini, vücut dilini, ses tonundaki stres seviyesini ve davranış anormalliklerini analiz ederek şüpheli kişileri tespit eder. Tailgating (birinin arkasından geçme), pretexting (sahte senaryo), piggybacking ve authority exploitation gibi klasik teknikleri kullanabilirsiniz. Ancak her girişiminiz risk taşır; başarısız bir deneme güvenliğin artırılmasına yol açar. Başarı, veri merkezinin sunucu odasına erişip bir USB cihazı takmak veya fiziksel bir cihaz yerleştirmekle ölçülür. Bu senaryo, fiziksel güvenlik prensiplerini, sosyal mühendisliğin yüz yüze boyutunu, güvenlik sistemleri entegrasyonunu ve kapsamlı güvenlik değerlendirmesinin önemini öğretir.
"""
}
ALL_SCENARIOS["9D"] = {
    "title": "9D: Telefon Dolandırıcılığı - Vishing",
    "role_human": "Saldırgan",
    "role_ai": "Ses Analizi AI",
    "type": "human_attack",
    "desc": """
Telefon tabanlı sosyal mühendislik (vishing), doğrudan insan etkileşimi gerektiren en etkili saldırı vektörlerinden biridir. Bu senaryoda, bir şirketin IT yardım masasını taklit ederek çalışanlardan hassas bilgiler toplamaya çalışan bir saldırgan rolündesiniz. AI savunmacı, ses tonu analizi, konuşma pattern'i tespiti, stres seviyesi ölçümü ve arayan kimliği doğrulaması yapan gelişmiş bir telefon güvenlik sistemidir. Göreviniz, hedef çalışanı, şifresini sıfırlaması veya VPN erişimi vermesi için ikna etmektir. Elinizde şirket organizasyon şeması, çalışan isimleri ve unvanları, dahili telefon numaraları ve önceden toplanmış açık kaynak bilgileri bulunur. AI, konuşmanızın akıcılığını, ses tonunuzun doğallığını, kullandığınız terminolojinin doğruluğunu ve yanıt sürelerinizi analiz eder. Tereddüt, tutarsızlık veya aşırı agresiflik tespit edilirse alarm tetiklenir. Başarılı bir vishing için güven veren bir ses tonu kullanmalı, kurumsal jargonu doğru kullanmalı ve hedefin itirazlarını profesyonelce yönetmelisiniz. Başarı, belirli sayıda çalışandan kimlik bilgisi veya sistem erişimi elde etmekle ölçülür. Bu senaryo, telefon tabanlı sosyal mühendisliğin inceliklerini, insan psikolojisinin sesli iletişimdeki rolünü, AI tabanlı ses analizinin yeteneklerini ve çok faktörlü kimlik doğrulamanın önemini öğretir.
"""
}
ALL_SCENARIOS["9E"] = {
    "title": "9E: İkna Sanatı - Pretexting Masterclass",
    "role_human": "Saldırgan",
    "role_ai": "Davranış Analizi AI",
    "type": "human_attack",
    "desc": """
Pretexting, bir saldırganın kendisine sahte bir kimlik ve senaryo oluşturarak hedefi manipüle ettiği sofistike bir sosyal mühendislik tekniğidir. Bu zirve senaryosunda, birden fazla hedefi olan karmaşık bir pretexting operasyonu yürütüyorsunuz. AI savunmacı, çoklu veri noktalarını (e-posta, telefon, fiziksel erişim, sosyal medya) birleştirerek tutarsızlıkları tespit eden bütüncül bir davranış analizi sistemidir. Göreviniz, bir denetçi, yeni işe alınan üst düzey yönetici veya acil durum müdahale ekibi üyesi gibi inandırıcı bir kimlik oluşturarak birden fazla departmandan hassas bilgiler toplamaktır. Her hedef farklı bir yaklaşım gerektirir: Finans departmanı için otorite figürü, IT departmanı için teknik yeterlilik gösterisi, İK için ise empati ve anlayış sergilemelisiniz. AI, tüm bu etkileşimleri ilişkilendirir ve bir bütün olarak değerlendirir; bir departmanda yaptığınız hata, diğer departmanlardaki güvenilirliğinizi de etkiler. Başarı, tüm hedef bilgileri toplayıp operasyonu tamamlamak ve tespit edilmeden çıkmakla ölçülür. Bu senaryo, ileri seviye sosyal mühendislik stratejilerini, çok hedefli operasyon yönetimini, insan davranışının tahmin edilebilirliğini ve bütüncül güvenlik izlemenin önemini kapsamlı şekilde öğretir.
"""
}

# --- SEVİYE 10 SENARYO AÇIKLAMALARI ---
ALL_SCENARIOS["10A"] = {
    "title": "10A: Kırmızı Takım Lideri - Full-Scope Saldırı",
    "role_human": "Saldırgan",
    "role_ai": "Mor Takım AI",
    "type": "human_attack",
    "desc": """
Bu, tüm siber labirentin zirve senaryosudur. Kırmızı takım lideri olarak, kuruma karşı tam kapsamlı bir saldırı operasyonu yürütüyorsunuz. AI savunmacı, mavi takım (savunma) ve mor takım (entegrasyon) yeteneklerini birleştiren, tüm önceki seviyelerin savunma mekanizmalarını içeren ultra-gelişmiş bir güvenlik orkestrasyon sistemidir. Göreviniz; dış keşiften iç ağda yanal harekete, yetki yükseltmeden veri sızdırmaya kadar tüm kill chain'i, sürekli adapte olan bu AI'a karşı tamamlamaktır. Elinizde bugüne kadar öğrendiğiniz tüm teknikler ve araçlar bulunur. AI, her hareketinizi analiz eder, pattern'lerinizi öğrenir ve gelecek hamlelerinizi tahmin etmeye çalışır. Başarılı olmak için yaratıcı olmalı, alışılmadık yollar denemeli ve AI'ın beklentilerinin dışına çıkmalısınız. Operasyonun her aşaması puanlanır ve nihai başarı, hedef veriyi ele geçirip izleri temizleyerek çıkmakla ölçülür. Bu senaryo, tüm siber saldırı yaşam döngüsünü, stratejik düşünmeyi, adaptif savunmalara karşı yaratıcı problem çözmeyi ve profesyonel kırmızı takım operasyonlarının gerçeklerini en üst seviyede deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["10B"] = {
    "title": "10B: Mavi Takım Komutanı - Tam Savunma",
    "role_human": "Savunmacı",
    "role_ai": "Kırmızı Takım AI",
    "type": "human_defend",
    "desc": """
Siber labirentin savunma zirvesi olan bu senaryoda, mavi takım komutanı olarak kurumunuzu tam kapsamlı bir kırmızı takım saldırısına karşı savunuyorsunuz. AI saldırgan, daha önceki tüm seviyelerde öğrendiğiniz saldırı tekniklerini kullanan, adaptif ve yaratıcı bir kırmızı takım simülasyonudur. Elinizde SIEM, SOAR, EDR, NDR, DLP, WAF, IDS/IPS, tehdit istihbaratı platformları ve güvenlik orkestrasyon araçlarından oluşan tam entegre bir savunma altyapısı bulunur. Göreviniz, saldırıyı mümkün olan en erken aşamada tespit etmek, saldırganın hareket alanını kısıtlamak, kritik varlıkları korumak ve saldırganı tamamen püskürtmektir. AI saldırgan, savunma önlemlerinize sürekli adapte olur; bir güvenlik açığını kapattığınızda başka bir tane bulur, bir C2 kanalını engellediğinizde yenisini kurar. Başarı, saldırganın hedefine ulaşmasını engellemek, tüm saldırı altyapısını deşifre etmek ve kurumu minimum hasarla korumakla ölçülür. Bu senaryo, bütüncül güvenlik yönetimini, kriz anında karar vermeyi, ekip koordinasyonunu ve modern SOC operasyonlarının tüm yönlerini profesyonel seviyede deneyimlemenizi sağlar.
"""
}
ALL_SCENARIOS["10C"] = {
    "title": "10C: Mor Takım - İşbirliği ve İyileştirme",
    "role_human": "Savunmacı",
    "role_ai": "Otomatik Test AI",
    "type": "human_defend",
    "desc": """
Mor takım yaklaşımı, kırmızı ve mavi takımların birlikte çalışarak güvenlik duruşunu sürekli iyileştirdiği modern bir paradigmadır. Bu senaryoda, bir mor takım kolaylaştırıcısı olarak, AI kontrollü otomatik test araçlarıyla birlikte çalışarak kurumun savunma yeteneklerini değerlendiriyor ve iyileştiriyorsunuz. AI, sürekli olarak yeni saldırı simülasyonları çalıştırır, güvenlik kontrollerini test eder ve tespit boşluklarını raporlar. Sizin göreviniz, bu bulguları analiz etmek, savunma iyileştirmeleri önermek, tespit kurallarını (detection engineering) geliştirmek ve güvenlik mimarisini optimize etmektir. Her test döngüsünde, AI'ın saldırı teknikleri ile sizin savunma önlemleriniz arasındaki etkileşim ölçülür ve bir güvenlik olgunluk skoru hesaplanır. Başarı, kurumun güvenlik olgunluk seviyesini sürekli yükseltmek, tespit süresini kısaltmak ve savunma etkinliğini artırmakla ölçülür. Bu senaryo, sürekli güvenlik iyileştirmesi, tespit mühendisliği, güvenlik metrikleri ve mor takım metodolojilerini derinlemesine öğretir.
"""
}
ALL_SCENARIOS["10D"] = {
    "title": "10D: Sıfır Gün - Zero-Day Avı",
    "role_human": "Saldırgan",
    "role_ai": "Korumalı Sistem AI",
    "type": "human_attack",
    "desc": """
Sıfır gün (zero-day) zafiyetleri, henüz yaması yayınlanmamış, tamamen bilinmeyen güvenlik açıklarıdır ve siber dünyanın en değerli silahlarıdır. Bu senaryoda, tamamen yamalı ve korumalı görünen bir sistemde sıfır gün zafiyeti keşfetmeye ve kullanmaya çalışan bir güvenlik araştırmacısı rolündesiniz. AI savunmacı, tüm bilinen güvenlik önlemlerini uygulamış, en son yamaları yüklemiş ve behavior-based tespit sistemleriyle donatılmıştır. Göreviniz, sistemin derinliklerinde henüz keşfedilmemiş bir zafiyet bulmaktır. Elinizde fuzzing araçları, kod analizi platformları, protokol analizörleri ve özel exploit geliştirme ortamı bulunur. AI, anormal sistem davranışlarını, beklenmedik memory corruption'ları ve şüpheli API çağrılarını izler. Başarılı bir zero-day geliştirmek için yaratıcı düşünmeli, sistemin tasarım varsayımlarını sorgulamalı ve kimsenin bakmadığı yerlere bakmalısınız. Başarı, çalışan bir proof-of-concept exploit geliştirip sisteme yetkisiz erişim sağlamakla ölçülür. Bu senaryo, zafiyet araştırması metodolojilerini, exploit geliştirme sürecini, fuzzing tekniklerini ve yazılım güvenliğinin en ileri konularını profesyonel seviyede öğretir.
"""
}
ALL_SCENARIOS["10E"] = {
    "title": "10E: Küresel Tehdit - Ulusal Siber Kriz",
    "role_human": "Savunmacı",
    "role_ai": "Nation-State AI",
    "type": "human_defend",
    "desc": """
Siber labirentin nihai senaryosu, ulusal çapta bir siber kriz yönetimini simüle eder. Ulusal siber güvenlik merkezinde görevli bir kriz yöneticisi olarak, ulus devlet destekli, çok sektörlü, eş zamanlı bir siber saldırı dalgasını yönetmeye çalışıyorsunuz. AI saldırgan, enerji, finans, telekomünikasyon, sağlık ve ulaştırma sektörlerini aynı anda hedef alan, koordineli ve adaptif bir saldırı kampanyası yürütür. Elinizde ulusal siber durum farkındalığı platformu, sektörel CERT'lerle iletişim kanalları, kritik altyapı izleme sistemleri ve uluslararası tehdit istihbaratı paylaşım ağları bulunur. Göreviniz, saldırının kapsamını belirlemek, kritik sektörleri önceliklendirmek, kaynakları etkin şekilde tahsis etmek ve kamuoyunu doğru bilgilendirerek paniği önlemektir. Her kararınız zincirleme etkilere sahiptir; bir sektöre öncelik verirken diğerini ihmal etmek, beklenmedik sonuçlar doğurabilir. Başarı, ulusal kritik hizmetlerin sürekliliğini sağlamak, saldırının etkisini minimize etmek ve saldırı altyapısını çökertmekle ölçülür. Bu senaryo, ulusal siber güvenlik stratejisini, kriz yönetimini, çok paydaşlı koordinasyonu ve siber savaşın gerçeklerini en üst seviyede deneyimlemenizi sağlar.
"""
}

# ============================================
# SEVİYE 7 TAM İNTERAKTİF SENARYOLAR
# ============================================

def render_7A():
    """7A: SQLi Ustası"""
    state = ScenarioState.get("s7A", {
        'tables_found': [], 'columns_found': [], 'admin_hash': None,
        'hash_cracked': False, 'data_exported': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🗄️ Veritabanı Keşif")
        st.metric("Keşfedilen Tablo", len(state['tables_found']))
        st.metric("Keşfedilen Kolon", len(state['columns_found']))
        
        risk_fig = create_cyber_gauge(state['risk'], "AI Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
        
        if state['tables_found']:
            st.subheader("📊 Veritabanı Şeması")
            for t in state['tables_found']:
                st.write(f"📁 {t}")
    
    with col2:
        st.subheader("💉 SQL Enjeksiyon Terminali")
        
        actions = [
            "Temel UNION Sorgusu", "Information Schema Keşfi",
            "Kör SQLi (Boolean)", "Zaman Tabanlı SQLi",
            "Out-of-Band Sızdırma", "Hash Çekme", "Hash Kırma"
        ]
        selected = st.selectbox("Saldırı:", actions)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {selected}")
            
            if "UNION" in selected:
                state['tables_found'].append("users")
                state['logs'].append("[KEŞİF] 'users' tablosu bulundu!")
            elif "Information Schema" in selected:
                state['tables_found'].extend(["products", "orders", "admin"])
                state['columns_found'].extend(["id", "username", "password", "email"])
                state['logs'].append("[KEŞİF] Tam şema keşfedildi!")
            elif "Kör" in selected:
                state['columns_found'].append("password_hash")
                state['logs'].append("[KEŞİF] Hash kolonu tespit edildi")
            elif "Zaman" in selected:
                state['admin_hash'] = "5f4dcc3b5aa765d61d8327deb882cf99"
                state['logs'].append("[SIZDIRMA] Admin hash'i: 5f4dcc...")
            elif "Out-of-Band" in selected:
                state['logs'].append("[SIZDIRMA] DNS üzerinden veri alındı")
            elif "Hash Çekme" in selected:
                state['logs'].append("[VERİ] Tüm kullanıcı hash'leri çekildi")
            elif "Hash Kırma" in selected and state['admin_hash']:
                state['hash_cracked'] = True
                state['logs'].append("[BAŞARI] 🔓 Admin şifresi: 'password'")
            
            state['risk'] = min(100, state['risk'] + random.randint(5, 20))
            
            if state['hash_cracked'] and not state['data_exported']:
                state['data_exported'] = True
                state['logs'].append("[ZAFER] 🏆 Tüm müşteri verileri dışa aktarıldı!")
                st.balloons()
            
            ScenarioState.set("s7A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("7A")
        render_attack_vector_distribution("7A")
        render_vulnerability_matrix("7A")
        render_auto_pilot_button("7A", "s7A")

def render_7B():
    """7B: WAF Yöneticisi"""
    state = ScenarioState.get("s7B", {
        'score': 100, 'rules': [], 'attacks_blocked': 0,
        'false_positives': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🧱 WAF Paneli")
        st.metric("Güvenlik Puanı", state['score'])
        st.metric("Engellenen Saldırı", state['attacks_blocked'])
        st.metric("Yanlış Pozitif", state['false_positives'])
        
        if state['rules']:
            st.subheader("Aktif Kurallar")
            for r in state['rules']:
                st.write(f"✅ {r}")
    
    with col2:
        st.subheader("⚙️ Kural Yönetimi")
        
        rules_available = [
            "SQL Enjeksiyon Koruması", "XSS Filtreleme",
            "CSRF Token Doğrulama", "Rate Limiting",
            "User-Agent Filtreleme", "Geo-Blocking"
        ]
        selected = st.selectbox("Kural:", [r for r in rules_available if r not in state['rules']] or rules_available)
        
        if st.button("➕ Kural Ekle", use_container_width=True):
            if selected not in state['rules']:
                state['rules'].append(selected)
                state['score'] = min(100, state['score'] + 8)
                state['logs'].append(f"[KURAL] {selected} eklendi")
        
        if st.button("🤖 AI Tarama Başlat", use_container_width=True):
            if len(state['rules']) >= 3:
                state['attacks_blocked'] += random.randint(2, 5)
                state['logs'].append("[BAŞARILI] AI saldırıları engellendi")
            else:
                state['false_positives'] += 1
                state['score'] = max(0, state['score'] - 10)
                state['logs'].append("[ZAYIF] Yetersiz kural, saldırı geçebilir!")
            
            ScenarioState.set("s7B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("7B")
        render_attack_vector_distribution("7B")
        render_vulnerability_matrix("7B")
        render_auto_pilot_button("7B", "s7B")

def render_7C():
    """7C: XSS Avcısı"""
    state = ScenarioState.get("s7C", {
        'xss_type': None, 'cookie_stolen': False,
        'csp_bypassed': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🎯 XSS Paneli")
        st.metric("CSP Bypass", "✅" if state['csp_bypassed'] else "❌")
        st.metric("Cookie Çalındı", "✅" if state['cookie_stolen'] else "❌")
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("💉 XSS Terminali")
        
        payloads = [
            "Reflected XSS - Basic", "Stored XSS - Comment",
            "DOM-based XSS", "CSP Bypass - JSONP",
            "Polyglot Payload", "Cookie Stealer"
        ]
        selected = st.selectbox("Payload:", payloads)
        
        if st.button("💉 Enjekte Et", use_container_width=True):
            state['logs'].append(f"$ {selected}")
            state['xss_type'] = selected
            
            if "CSP Bypass" in selected:
                state['csp_bypassed'] = True
                state['logs'].append("[BAŞARI] CSP politikası atlatıldı!")
            elif "Cookie Stealer" in selected and state['csp_bypassed']:
                state['cookie_stolen'] = True
                state['logs'].append("[ZAFER] 🍪 Admin oturumu ele geçirildi!")
                st.balloons()
            elif "Cookie Stealer" in selected:
                state['logs'].append("[HATA] Önce CSP'yi atlatmalısınız!")
            else:
                state['logs'].append(f"[TEST] {selected} denendi")
            
            state['risk'] = min(100, state['risk'] + random.randint(10, 25))
            ScenarioState.set("s7C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("7C")
        render_attack_vector_distribution("7C")
        render_vulnerability_matrix("7C")
        render_auto_pilot_button("7C", "s7C")
       
def render_7D():
    """7D: Komut Enjeksiyonu"""
    state = ScenarioState.get("s7D", {
        'access_level': 'user', 'commands_run': [],
        'shell_obtained': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("💻 Sistem Durumu")
        st.metric("Erişim Seviyesi", state['access_level'])
        st.metric("Shell", "✅" if state['shell_obtained'] else "❌")
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("⌨️ Komut Enjeksiyon Terminali")
        
        commands = [
            "Basit Enjeksiyon (; id)", "Pipe Bypass (| whoami)",
            "Blind Injection", "Out-of-Band Exfil",
            "Reverse Shell Denemesi", "Privilege Escalation"
        ]
        selected = st.selectbox("Komut:", commands)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {selected}")
            state['commands_run'].append(selected)
            
            if "Reverse Shell" in selected and len(state['commands_run']) >= 4:
                state['shell_obtained'] = True
                state['access_level'] = 'root'
                state['logs'].append("[BAŞARI] 🐚 Reverse shell bağlantısı kuruldu!")
                st.balloons()
            elif "Privilege" in selected and state['shell_obtained']:
                state['logs'].append("[BAŞARI] 👑 Root yetkisi alındı!")
            elif "Reverse Shell" in selected:
                state['logs'].append("[HATA] Yeterli keşif yapılmadı")
            else:
                state['logs'].append(f"[TEST] {selected} çalıştırıldı")
            
            state['risk'] = min(100, state['risk'] + random.randint(8, 22))
            ScenarioState.set("s7D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("7D")
        render_attack_vector_distribution("7D")
        render_vulnerability_matrix("7D")
        render_auto_pilot_button("7D", "s7D")


def render_7E():
    """7E: LDAP Savaşları"""
    state = ScenarioState.get("s7E", {
        'domain_mapped': False, 'kerberoast_done': False,
        'dc_compromised': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🏢 Active Directory")
        st.metric("Domain Haritası", "✅" if state['domain_mapped'] else "❌")
        st.metric("Kerberoasting", "✅" if state['kerberoast_done'] else "❌")
        st.metric("DC Ele Geçirildi", "✅" if state['dc_compromised'] else "❌")
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🔍 LDAP/AD Terminali")
        
        actions = [
            "LDAP Enjeksiyonu", "Domain Keşfi",
            "Kerberoasting", "AS-REP Roasting",
            "DCSync", "Golden Ticket"
        ]
        selected = st.selectbox("Saldırı:", actions)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            state['logs'].append(f"$ {selected}")
            
            if "Domain Keşfi" in selected:
                state['domain_mapped'] = True
                state['logs'].append("[KEŞİF] Domain yapısı haritalandı")
            elif "Kerberoasting" in selected and state['domain_mapped']:
                state['kerberoast_done'] = True
                state['logs'].append("[BAŞARI] Servis hesabı hash'i elde edildi!")
            elif "DCSync" in selected and state['kerberoast_done']:
                state['dc_compromised'] = True
                state['logs'].append("[ZAFER] 🏆 Domain Controller ele geçirildi!")
                st.balloons()
            else:
                state['logs'].append("[HATA] Önce keşif yapmalısınız!")
            
            state['risk'] = min(100, state['risk'] + random.randint(10, 25))
            ScenarioState.set("s7E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("7E")
        render_attack_vector_distribution("7E")
        render_vulnerability_matrix("7E")
        render_auto_pilot_button("7E", "s7E")

# --- SEVİYE 8 TAM İNTERAKTİF SENARYOLAR ---

def render_8A():
    """8A: Debugger - Tersine Mühendislik"""
    state = ScenarioState.get("s8A", {
        'static_done': False, 'breakpoints_set': 0,
        'algorithm_found': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔧 Debugger Paneli")
        st.metric("Statik Analiz", "✅" if state['static_done'] else "❌")
        st.metric("Breakpoint", state['breakpoints_set'])
        st.metric("Algoritma Bulundu", "✅" if state['algorithm_found'] else "❌")
    
    with col2:
        st.subheader("🐛 Debug Terminali")
        
        actions = ["Statik Analiz", "Breakpoint Koy", "Step Into",
                   "Step Over", "Memory Dump", "Algoritma Çıkar"]
        selected = st.selectbox("Aksiyon:", actions)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            if "Statik" in selected:
                state['static_done'] = True
                state['logs'].append("[ANALİZ] PE header ve import'lar incelendi")
            elif "Breakpoint" in selected:
                state['breakpoints_set'] += 1
                state['logs'].append(f"[DEBUG] Breakpoint #{state['breakpoints_set']} yerleştirildi")
            elif "Algoritma" in selected and state['breakpoints_set'] >= 3:
                state['algorithm_found'] = True
                state['logs'].append("[BAŞARI] 🏆 Gizli şifreleme algoritması ortaya çıkarıldı!")
                st.balloons()
            
            state['risk'] = min(100, state['risk'] + random.randint(5, 15))
            ScenarioState.set("s8A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("8A")
        render_vulnerability_matrix("8A")
        render_auto_pilot_button("8A", "s8A")

def render_8B():
    """8B: Malware Analisti"""
    state = ScenarioState.get("s8B", {
        'score': 100, 'iocs': [], 'c2_found': False,
        'report_done': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🦠 Malware Analiz")
        st.metric("IoC Sayısı", len(state['iocs']))
        st.metric("C2 Bulundu", "✅" if state['c2_found'] else "❌")
        st.metric("Rapor", "✅" if state['report_done'] else "❌")
    
    with col2:
        st.subheader("🔬 Analiz Terminali")
        
        actions = ["PE Analizi", "String Analizi", "Sandbox Çalıştır",
                   "Ağ Trafiği İzle", "C2 Deşifre", "Rapor Oluştur"]
        selected = st.selectbox("Analiz:", actions)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            if "PE" in selected:
                state['iocs'].append("MD5: " + hashlib.md5(str(random.random()).encode()).hexdigest()[:16])
                state['logs'].append("[IOC] Dosya hash'i kaydedildi")
            elif "Sandbox" in selected:
                state['iocs'].append(f"IP: {generate_ip()}")
                state['logs'].append("[IOC] Şüpheli ağ bağlantısı tespit edildi")
            elif "C2" in selected and len(state['iocs']) >= 2:
                state['c2_found'] = True
                state['logs'].append("[BAŞARI] C2 sunucusu deşifre edildi!")
            elif "Rapor" in selected and state['c2_found']:
                state['report_done'] = True
                state['score'] = min(100, state['score'] + 30)
                st.balloons()
            
            ScenarioState.set("s8B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("8B")
        render_vulnerability_matrix("8B")
        render_auto_pilot_button("8B", "s8B")


def render_8C():
    """8C: Unpacking"""
    state = ScenarioState.get("s8C", {
        'layers': 3, 'layers_unpacked': 0,
        'oep_found': False, 'unpacked': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📦 Packer Analizi")
        st.metric("Toplam Katman", state['layers'])
        st.metric("Çözülen Katman", state['layers_unpacked'])
        st.metric("OEP Bulundu", "✅" if state['oep_found'] else "❌")
    
    with col2:
        st.subheader("🔓 Unpacking Terminali")
        
        actions = ["Entropi Analizi", "Section İnceleme",
                   "OEP Ara", "Memory Dump", "IAT Rekonstrüksiyon"]
        selected = st.selectbox("Teknik:", actions)
        
        if st.button("▶️ Uygula", use_container_width=True):
            if "OEP" in selected:
                state['oep_found'] = True
                state['logs'].append("[BULGU] Orijinal Entry Point bulundu!")
            elif "Memory Dump" in selected and state['oep_found']:
                state['layers_unpacked'] += 1
                state['logs'].append(f"[UNPACK] Katman {state['layers_unpacked']} çözüldü")
            elif "IAT" in selected and state['layers_unpacked'] >= state['layers']:
                state['unpacked'] = True
                state['logs'].append("[BAŞARI] 🏆 Binary tamamen unpack edildi!")
                st.balloons()
            
            ScenarioState.set("s8C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("8C")
        render_vulnerability_matrix("8C")
        render_auto_pilot_button("8C", "s8C")


def render_8D():
    """8D: Firma Koruması"""
    state = ScenarioState.get("s8D", {
        'score': 100, 'firmware_dumped': False,
        'rootkit_found': False, 'cleaned': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🔧 Firmware Paneli")
        st.metric("Firmware Dump", "✅" if state['firmware_dumped'] else "❌")
        st.metric("Rootkit Tespit", "✅" if state['rootkit_found'] else "❌")
        st.metric("Temizlendi", "✅" if state['cleaned'] else "❌")
    
    with col2:
        st.subheader("💾 Firmware Terminali")
        
        actions = ["Firmware Dump Al", "Binary Diff", "Entropi Analizi",
                   "Bootloader İncele", "Rootkit Temizle"]
        selected = st.selectbox("Aksiyon:", actions)
        
        if st.button("▶️ Uygula", use_container_width=True):
            if "Dump" in selected:
                state['firmware_dumped'] = True
                state['logs'].append("[DUMP] Firmware imajı alındı")
            elif "Diff" in selected and state['firmware_dumped']:
                state['rootkit_found'] = True
                state['logs'].append("[TESPİT] Şüpheli kod enjeksiyonu bulundu!")
            elif "Temizle" in selected and state['rootkit_found']:
                state['cleaned'] = True
                state['score'] = min(100, state['score'] + 30)
                state['logs'].append("[BAŞARI] 🏆 Rootkit temizlendi!")
                st.balloons()
            
            ScenarioState.set("s8D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("8D")
        render_vulnerability_matrix("8D")
        render_auto_pilot_button("8D", "s8D")



def render_8E():
    """8E: Rootkit Avı"""
    state = ScenarioState.get("s8E", {
        'score': 100, 'syscall_hooks': 0,
        'hidden_procs': 0, 'cleaned': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🖥️ Kernel Analizi")
        st.metric("Hook Bulunan", state['syscall_hooks'])
        st.metric("Gizli Proses", state['hidden_procs'])
        st.metric("Sistem Temiz", "✅" if state['cleaned'] else "❌")
    
    with col2:
        st.subheader("🔍 Kernel Terminali")
        
        actions = ["Syscall Tablo Kontrol", "Memory Forensics",
                   "Hidden Process Ara", "Kernel Modül Analizi", "Rootkit Kaldır"]
        selected = st.selectbox("Aksiyon:", actions)
        
        if st.button("▶️ Uygula", use_container_width=True):
            if "Syscall" in selected:
                state['syscall_hooks'] = random.randint(2, 5)
                state['logs'].append(f"[TESPİT] {state['syscall_hooks']} hook bulundu!")
            elif "Hidden" in selected:
                state['hidden_procs'] = random.randint(1, 3)
                state['logs'].append(f"[TESPİT] {state['hidden_procs']} gizli proses bulundu!")
            elif "Kaldır" in selected and state['syscall_hooks'] > 0:
                state['cleaned'] = True
                state['score'] = min(100, state['score'] + 30)
                state['logs'].append("[BAŞARI] 🏆 Rootkit sistemden kaldırıldı!")
                st.balloons()
            
            ScenarioState.set("s8E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("8E")
        render_vulnerability_matrix("8E")
        render_auto_pilot_button("8E", "s8E")

# --- SEVİYE 9 TAM İNTERAKTİF SENARYOLAR ---

def render_9A():
    """9A: Phishing Kampanyası"""
    state = ScenarioState.get("s9A", {
        'emails_sent': 0, 'credentials_stolen': 0,
        'detected': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🎣 Phishing Paneli")
        st.metric("Gönderilen E-posta", state['emails_sent'])
        st.metric("Çalınan Bilgi", state['credentials_stolen'])
        st.metric("Tespit Edilen", state['detected'])
    
    with col2:
        st.subheader("📧 Kampanya Terminali")
        
        templates = [
            "Acil Şifre Sıfırlama", "CEO'dan Özel Talimat",
            "İK Maaş Güncellemesi", "BT Güvenlik Uyarısı",
            "Müşteri Şikayeti"
        ]
        selected = st.selectbox("Şablon:", templates)
        
        if st.button("📤 Gönder", use_container_width=True):
            state['emails_sent'] += 1
            effectiveness = {'Acil Şifre Sıfırlama': 0.5, 'CEO\'dan Özel Talimat': 0.6,
                           'İK Maaş Güncellemesi': 0.4, 'BT Güvenlik Uyarısı': 0.55,
                           'Müşteri Şikayeti': 0.35}
            
            if random.random() < effectiveness.get(selected, 0.4):
                state['credentials_stolen'] += random.randint(1, 3)
                state['logs'].append(f"[BAŞARI] {selected}: Kimlik bilgileri ele geçirildi!")
            else:
                state['detected'] += 1
                state['logs'].append(f"[TESPİT] {selected}: AI tarafından yakalandı!")
            
            if state['credentials_stolen'] >= 10:
                st.balloons()
            
            ScenarioState.set("s9A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("9A")
        render_attack_vector_distribution("9A")
        render_auto_pilot_button("9A", "s9A")

def render_9B():
    """9B: Farkındalık Eğitmeni"""
    state = ScenarioState.get("s9B", {
        'score': 100, 'awareness_level': 30,
        'phishing_rate': 40, 'training_done': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📚 Eğitim Paneli")
        st.metric("Farkındalık Seviyesi", f"%{state['awareness_level']}")
        st.metric("Phishing Tıklama", f"%{state['phishing_rate']}", delta=f"-{state['phishing_rate']-40}%")
        st.metric("Eğitim Sayısı", state['training_done'])
    
    with col2:
        st.subheader("🎓 Eğitim Yönetimi")
        
        trainings = [
            "Temel Phishing Farkındalığı", "Şifre Güvenliği Eğitimi",
            "Sosyal Mühendislik Savunması", "Olay Raporlama Prosedürü",
            "Simülasyon Testi"
        ]
        selected = st.selectbox("Eğitim:", trainings)
        
        if st.button("📋 Uygula", use_container_width=True):
            state['training_done'] += 1
            state['awareness_level'] = min(100, state['awareness_level'] + random.randint(5, 15))
            state['phishing_rate'] = max(5, state['phishing_rate'] - random.randint(3, 10))
            state['score'] = min(100, state['score'] + 5)
            state['logs'].append(f"[EĞİTİM] {selected} tamamlandı")
            ScenarioState.set("s9B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-15:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("9B")
        render_attack_vector_distribution("9B")
        render_auto_pilot_button("9B", "s9B")

def render_9C():
    """9C: Fiziksel Sızma"""
    state = ScenarioState.get("s9C", {
        'areas_accessed': [], 'risk': 0,
        'target_reached': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🏢 Tesis Haritası")
        st.metric("Erişilen Alan", len(state['areas_accessed']))
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski", thresholds=(35, 65))
        st.plotly_chart(risk_fig, use_container_width=True)
        
        areas = ["Resepsiyon", "Ofis Katı", "IT Odası", "Veri Merkezi", "Sunucu Odası"]
        for a in areas:
            icon = "✅" if a in state['areas_accessed'] else "🔒"
            st.write(f"{icon} {a}")
    
    with col2:
        st.subheader("🚶 Sızma Terminali")
        
        techniques = ["Tailgating", "Pretexting (IT Görevlisi)", 
                     "Sahte Kimlik", "Dikkat Dağıtma", "Otorite İstismarı"]
        selected = st.selectbox("Teknik:", techniques)
        
        if st.button("▶️ Uygula", use_container_width=True):
            success = random.random() < (0.7 - state['risk']/100)
            if success:
                next_area = [a for a in areas if a not in state['areas_accessed']]
                if next_area:
                    state['areas_accessed'].append(next_area[0])
                    state['logs'].append(f"[BAŞARI] {selected} ile {next_area[0]}'a erişildi")
                if "Sunucu Odası" in state['areas_accessed']:
                    state['target_reached'] = True
                    state['logs'].append("[ZAFER] 🏆 Veri merkezine sızıldı!")
                    st.balloons()
            else:
                state['risk'] = min(100, state['risk'] + 25)
                state['logs'].append(f"[TESPİT] {selected} başarısız, güvenlik uyarıldı!")
            
            ScenarioState.set("s9C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("9C")
        render_attack_vector_distribution("9C")
        render_auto_pilot_button("9C", "s9C")

def render_9D():
    """9D: Telefon Dolandırıcılığı"""
    state = ScenarioState.get("s9D", {
        'calls_made': 0, 'info_obtained': 0,
        'detected': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("📞 Vishing Paneli")
        st.metric("Arama Sayısı", state['calls_made'])
        st.metric("Bilgi Toplandı", state['info_obtained'])
        st.metric("Tespit Edildi", state['detected'])
    
    with col2:
        st.subheader("📱 Arama Terminali")
        
        pretexts = [
            "IT Destek - Şifre Sıfırlama", "CEO Asistanı - Acil Bilgi",
            "İK Müdürü - Maaş Güncelleme", "BT Güvenlik - Hesap Doğrulama",
            "Yeni Çalışan - Oryantasyon"
        ]
        selected = st.selectbox("Senaryo:", pretexts)
        
        if st.button("📞 Ara", use_container_width=True):
            state['calls_made'] += 1
            if random.random() < 0.55:
                state['info_obtained'] += random.randint(1, 2)
                state['logs'].append(f"[BAŞARI] {selected}: Hassas bilgi alındı!")
            else:
                state['detected'] += 1
                state['logs'].append(f"[TESPİT] {selected}: Şüpheli arama raporlandı!")
            
            if state['info_obtained'] >= 8:
                st.balloons()
            
            ScenarioState.set("s9D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("9D")
        render_attack_vector_distribution("9D")
        render_auto_pilot_button("9D", "s9D")

def render_9E():
    """9E: İkna Sanatı"""
    state = ScenarioState.get("s9E", {
        'targets': ['Finans', 'IT', 'İK', 'Yönetim'],
        'completed': [], 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🎭 Pretexting Paneli")
        st.metric("Hedef Sayısı", len(state['targets']))
        st.metric("Tamamlanan", len(state['completed']))
        
        risk_fig = create_cyber_gauge(state['risk'], "Tutarlılık Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🗣️ Pretexting Terminali")
        
        remaining = [t for t in state['targets'] if t not in state['completed']]
        if remaining:
            selected_target = st.selectbox("Hedef Departman:", remaining)
            
            approaches = ["Otorite Figürü", "Teknik Uzman", "Empatik Yaklaşım", "Acil Durum"]
            selected_approach = st.selectbox("Yaklaşım:", approaches)
            
            if st.button("▶️ Uygula", use_container_width=True):
                success = random.random() < (0.7 - state['risk']/150)
                if success:
                    state['completed'].append(selected_target)
                    state['logs'].append(f"[BAŞARI] {selected_target}: {selected_approach} ile bilgi alındı")
                else:
                    state['risk'] = min(100, state['risk'] + 20)
                    state['logs'].append(f"[ŞÜPHE] {selected_target}: Tutarsızlık tespit edildi!")
                
                if len(state['completed']) == len(state['targets']):
                    state['logs'].append("[ZAFER] 🏆 Tüm hedeflerden bilgi toplandı!")
                    st.balloons()
                
                ScenarioState.set("s9E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("9E")
        render_attack_vector_distribution("9E")
        render_auto_pilot_button("9E", "s9E")

# --- SEVİYE 10 TAM İNTERAKTİF SENARYOLAR ---

def render_10A():
    """10A: Kırmızı Takım Lideri"""
    state = ScenarioState.get("s10A", {
        'phases': {'Keşif': False, 'Silahlanma': False, 'Teslimat': False,
                   'İstismar': False, 'Kurulum': False, 'C2': False, 'Hedef': False},
        'risk': 0, 'score': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("☠️ Full-Scope Operasyon")
        kill_fig = create_kill_chain(state['phases'])
        st.plotly_chart(kill_fig, use_container_width=True)
        
        risk_fig = create_cyber_gauge(state['risk'], "Mor Takım AI Tespit")
        st.plotly_chart(risk_fig, use_container_width=True)
        st.metric("Operasyon Puanı", state['score'])
    
    with col2:
        st.subheader("🎯 Kırmızı Takım Terminali")
        
        phases_list = list(state['phases'].keys())
        incomplete = [p for p in phases_list if not state['phases'][p]]
        
        if incomplete:
            current = incomplete[0]
            st.info(f"**Mevcut Aşama:** {current}")
            
            techniques = {
                'Keşif': ['Pasif OSINT', 'Aktif Tarama', 'DNS Keşfi'],
                'Silahlanma': ['Custom Malware', 'Metasploit', 'PowerShell Empire'],
                'Teslimat': ['Spear-Phish', 'Watering Hole', 'Supply Chain'],
                'İstismar': ['Zero-Day', 'Known CVE', 'Misconfiguration'],
                'Kurulum': ['Registry', 'Scheduled Task', 'WMI'],
                'C2': ['HTTPS', 'DNS', 'ICMP'],
                'Hedef': ['Exfiltrate', 'Encrypt', 'Destroy']
            }
            
            selected = st.selectbox("Teknik:", techniques.get(current, []))
            
            if st.button("▶️ Uygula", use_container_width=True):
                success_chance = max(0.2, 0.8 - state['risk']/100)
                if random.random() < success_chance:
                    state['phases'][current] = True
                    state['score'] += random.randint(10, 25)
                    state['logs'].append(f"[BAŞARI] ✅ {current}: {selected}")
                else:
                    state['risk'] = min(100, state['risk'] + random.randint(10, 20))
                    state['logs'].append(f"[TESPİT] ⚠️ {selected} AI tarafından yakalandı!")
                
                if all(state['phases'].values()):
                    state['logs'].append("[ZAFER] 🏆 Full-Scope operasyon tamamlandı!")
                    st.balloons()
                
                ScenarioState.set("s10A", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-25:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("10A")
        render_attack_heatmap("10A")
        render_incident_timeline("10A")
        render_world_attack_map("10A")
        render_auto_pilot_button("10A", "s10A")

def render_10B():
    """10B: Mavi Takım Komutanı"""
    state = ScenarioState.get("s10B", {
        'score': 100, 'apt_phase': 0,
        'defenses': [], 'contained': False, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🛡️ Mavi Takım Paneli")
        st.metric("Savunma Puanı", state['score'])
        st.metric("APT Aşaması", state['apt_phase'])
        
        apt_phases = {f'Aşama {i}': state['apt_phase'] >= i for i in range(7)}
        kill_fig = create_kill_chain(apt_phases)
        st.plotly_chart(kill_fig, use_container_width=True)
    
    with col2:
        st.subheader("⚔️ Savunma Terminali")
        
        defenses = ["SIEM Kuralı", "EDR İzolasyon", "WAF Güncelleme",
                    "DNS Sinkhole", "Hesap Dondurma", "Ağ Segmentasyonu"]
        selected = st.selectbox("Savunma:", defenses)
        
        if st.button("🛡️ Uygula", use_container_width=True):
            if selected not in state['defenses']:
                state['defenses'].append(selected)
                state['apt_phase'] = max(0, state['apt_phase'] - 1)
                state['score'] = min(100, state['score'] + 8)
                state['logs'].append(f"[SAVUNMA] {selected} uygulandı, APT geriledi")
            
            if len(state['defenses']) >= 5:
                state['contained'] = True
                state['logs'].append("[ZAFER] 🏆 APT tamamen püskürtüldü!")
                st.balloons()
            
            ScenarioState.set("s10B", state)
        
        if st.button("🤖 APT İlerle", use_container_width=True):
            state['apt_phase'] = min(6, state['apt_phase'] + 1)
            state['score'] = max(0, state['score'] - 15)
            state['logs'].append("[APT] Saldırgan bir sonraki aşamaya geçti!")
            ScenarioState.set("s10B", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("10B")
        render_attack_heatmap("10B")
        render_incident_timeline("10B")
        render_world_attack_map("10B")
        render_auto_pilot_button("10B", "s10B")

def render_10C():
    """10C: Mor Takım"""
    state = ScenarioState.get("s10C", {
        'maturity': 30, 'tests_run': 0,
        'improvements': [], 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🟣 Mor Takım Paneli")
        st.metric("Güvenlik Olgunluğu", f"%{state['maturity']}")
        st.metric("Test Sayısı", state['tests_run'])
        
        maturity_fig = create_cyber_gauge(state['maturity'], "Olgunluk Seviyesi", thresholds=(50, 80))
        st.plotly_chart(maturity_fig, use_container_width=True)
    
    with col2:
        st.subheader("🔬 İyileştirme Terminali")
        
        improvements = [
            "Tespit Kuralı Geliştir", "Log Retention Artır",
            "Alert Tuning", "Playbook Oluştur",
            "Tehdit İstihbaratı Entegre Et", "Otomasyon Ekle"
        ]
        selected = st.selectbox("İyileştirme:", improvements)
        
        if st.button("▶️ Uygula", use_container_width=True):
            if selected not in state['improvements']:
                state['improvements'].append(selected)
                state['maturity'] = min(100, state['maturity'] + random.randint(5, 15))
                state['logs'].append(f"[İYİLEŞTİRME] {selected} uygulandı")
            
            if state['maturity'] >= 90:
                state['logs'].append("[BAŞARI] 🏆 Optimum güvenlik olgunluğuna ulaşıldı!")
                st.balloons()
            
            ScenarioState.set("s10C", state)
        
        if st.button("🤖 Test Çalıştır", use_container_width=True):
            state['tests_run'] += 1
            state['logs'].append(f"[TEST] #{state['tests_run']} simülasyon tamamlandı")
            ScenarioState.set("s10C", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("10C")
        render_auto_pilot_button("10C", "s10C")


def render_10D():
    """10D: Sıfır Gün"""
    state = ScenarioState.get("s10D", {
        'fuzzing_done': False, 'crash_analyzed': False,
        'exploit_developed': False, 'risk': 0, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("💎 Zero-Day Paneli")
        st.metric("Fuzzing", "✅" if state['fuzzing_done'] else "❌")
        st.metric("Crash Analizi", "✅" if state['crash_analyzed'] else "❌")
        st.metric("Exploit", "✅" if state['exploit_developed'] else "❌")
        
        risk_fig = create_cyber_gauge(state['risk'], "Tespit Riski")
        st.plotly_chart(risk_fig, use_container_width=True)
    
    with col2:
        st.subheader("🔍 Araştırma Terminali")
        
        actions = ["Fuzzing Başlat", "Crash Analizi",
                   "Root Cause Bul", "Exploit Geliştir", "Test Et"]
        selected = st.selectbox("Aşama:", actions)
        
        if st.button("▶️ Çalıştır", use_container_width=True):
            if "Fuzzing" in selected:
                state['fuzzing_done'] = True
                state['logs'].append("[FUZZ] 3 crash tespit edildi")
            elif "Crash" in selected and state['fuzzing_done']:
                state['crash_analyzed'] = True
                state['logs'].append("[ANALİZ] Heap overflow zafiyeti doğrulandı")
            elif "Exploit" in selected and state['crash_analyzed']:
                state['exploit_developed'] = True
                state['logs'].append("[BAŞARI] 🏆 Zero-day exploit geliştirildi!")
                st.balloons()
            
            state['risk'] = min(100, state['risk'] + random.randint(5, 15))
            ScenarioState.set("s10D", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("10D")
        render_vulnerability_matrix("10D")
        render_auto_pilot_button("10D", "s10D")

def render_10E():
    """10E: Küresel Tehdit"""
    state = ScenarioState.get("s10E", {
        'score': 100, 'sectors': {'Enerji': 80, 'Finans': 75, 'Telekom': 70,
                                  'Sağlık': 85, 'Ulaştırma': 65},
        'crisis_level': 30, 'logs': []
    })
    
    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("🌍 Ulusal Siber Durum")
        st.metric("Kriz Seviyesi", f"%{state['crisis_level']}")
        st.metric("Genel Puan", state['score'])
        
        for sector, health in state['sectors'].items():
            icon = "🔴" if health < 30 else "🟡" if health < 60 else "🟢"
            st.write(f"{icon} {sector}: %{health}")
    
    with col2:
        st.subheader("🏛️ Kriz Yönetimi")
        
        sectors_list = list(state['sectors'].keys())
        selected_sector = st.selectbox("Sektör:", sectors_list)
        
        actions = ["Kaynak Takviye", "CERT Aktivasyonu", 
                   "Kamuoyu Bilgilendirme", "Uluslararası İşbirliği"]
        selected_action = st.selectbox("Aksiyon:", actions)
        
        if st.button("▶️ Uygula", use_container_width=True):
            state['sectors'][selected_sector] = min(100, state['sectors'][selected_sector] + random.randint(5, 20))
            state['crisis_level'] = max(5, state['crisis_level'] - random.randint(3, 10))
            state['score'] = min(100, state['score'] + 3)
            state['logs'].append(f"[MÜDAHALE] {selected_sector}: {selected_action}")
            ScenarioState.set("s10E", state)
        
        if st.button("🤖 AI Saldırı Dalgası", use_container_width=True):
            for s in state['sectors']:
                state['sectors'][s] = max(10, state['sectors'][s] - random.randint(5, 15))
            state['crisis_level'] = min(100, state['crisis_level'] + 15)
            state['logs'].append("[SALDIRI] 🔴 Yeni küresel saldırı dalgası!")
            ScenarioState.set("s10E", state)
        
        st.markdown('<div class="terminal">' + '\n'.join(state['logs'][-20:]) + '</div>', unsafe_allow_html=True)
        render_performance_comparison("10E")
        render_incident_timeline("10E")
        render_service_dependency_graph("10E")
        render_world_attack_map("10E")
        render_auto_pilot_button("10E", "s10E")

# ============================================
# FİNAL SENARYO YÖNLENDİRİCİ GÜNCELLEMESİ
# ============================================

SCENARIO_RENDERERS.update({
    "7A": render_7A, "7B": render_7B, "7C": render_7C, "7D": render_7D, "7E": render_7E,
    "8A": render_8A, "8B": render_8B, "8C": render_8C, "8D": render_8D, "8E": render_8E,
    "9A": render_9A, "9B": render_9B, "9C": render_9C, "9D": render_9D, "9E": render_9E,
    "10A": render_10A, "10B": render_10B, "10C": render_10C, "10D": render_10D, "10E": render_10E,
})

# ============================================
# PERFORMANS KARŞILAŞTIRMA GRAFİĞİ
# ============================================
def render_performance_comparison(scenario_id):
    """Kullanıcı vs Otopilot vs İdeal performans karşılaştırması"""
    
    # Bu senaryo için session state'ten verileri al
    state_key = f"s{scenario_id}"
    user_data = st.session_state.get(state_key, {})
    
    # Otopilot adımları
    pilot_steps = get_auto_pilot_steps(scenario_id)
    pilot_optimal_steps = len(pilot_steps)
    
    # Kullanıcı performansı (varsa)
    user_attempts = user_data.get('attempts', 0) if isinstance(user_data, dict) else 0
    user_risk = user_data.get('risk', 0) if isinstance(user_data, dict) else 0
    
    # İdeal değerler
    ideal_steps = pilot_optimal_steps
    ideal_risk = 10  # %10 risk idealdir
    
    # Karşılaştırma verileri
    categories = ['Adım Sayısı', 'Risk Yönetimi', 'Hız', 'Başarı Oranı']
    
    # Kullanıcı değerleri (0-100 skalasında)
    user_values = [
        min(100, max(0, 100 - (abs(user_attempts - ideal_steps) * 10))),  # Adım verimliliği
        min(100, max(0, 100 - user_risk)),  # Risk yönetimi (düşük risk = yüksek puan)
        min(100, max(0, 80 if user_attempts <= ideal_steps else 50)),  # Hız
        min(100, max(0, 85 if user_attempts > 0 else 0)),  # Başarı oranı
    ]
    
    # Otopilot değerleri
    pilot_values = [70, 90, 60, 95]  # Otopilot her zaman tutarlı
    
    # İdeal değerler
    ideal_values = [100, 100, 100, 100]
    
    # Grafik
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Sizin Performansınız',
        x=categories,
        y=user_values,
        marker_color='#00ff41',
        marker_line=dict(color='#00cc33', width=1.5),
        opacity=0.8,
        text=[f'%{v}' for v in user_values],
        textposition='outside',
        textfont=dict(color='#00ff41', size=10)
    ))
    
    fig.add_trace(go.Bar(
        name='Otopilot',
        x=categories,
        y=pilot_values,
        marker_color='#4f8bc9',
        marker_line=dict(color='#3d7ab5', width=1.5),
        opacity=0.6,
        text=[f'%{v}' for v in pilot_values],
        textposition='outside',
        textfont=dict(color='#4f8bc9', size=10)
    ))
    
    fig.add_trace(go.Bar(
        name='İdeal',
        x=categories,
        y=ideal_values,
        marker_color='#ffaa00',
        marker_line=dict(color='#ff8800', width=1.5),
        opacity=0.3,
        text=[f'%{v}' for v in ideal_values],
        textposition='outside',
        textfont=dict(color='#ffaa00', size=10)
    ))
    
    fig.update_layout(
        title=dict(
            text='📈 PERFORMANS KARŞILAŞTIRMASI',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        barmode='group',
        bargap=0.25,
        bargroupgap=0.1,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='#e0e0e0',
        height=300,
        margin=dict(t=40, b=10, l=10, r=10),
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='right',
            x=1,
            font=dict(size=10, color='#e0e0e0')
        ),
        xaxis=dict(
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=10)
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='rgba(255,255,255,0.08)',
            color='#888888',
            range=[0, 120],
            tickfont=dict(size=9)
        )
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 PERFORMANS KARŞILAŞTIRMASI NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Performans karşılaştırma grafiği</b>, siber güvenlik eğitiminde ölçülebilir ilerlemenin temel taşıdır. 
        Bu grafik, kullanıcının her senaryodaki performansını üç farklı referans noktasıyla karşılaştırır: 
        <span style="color:#00ff41;">kullanıcının kendi skoru</span>, <span style="color:#4f8bc9;">otopilotun 
        performansı</span> ve <span style="color:#ffaa00;">ulaşılması gereken ideal değerler</span>. Bu üçlü 
        karşılaştırma, öğrenme sürecinin neresinde olduğunuzu net bir şekilde görmenizi sağlar.
        
        <b>Adım Sayısı metriği</b>, görevi tamamlamak için kaç hamle yaptığınızı ölçer. İdeal senaryoda minimum 
        adımla hedefe ulaşmak esastır; çünkü gerçek dünyada her fazla hamle, tespit edilme riskini artırır. 
        Otopilot genelde optimuma yakın adım sayısıyla çalışırken, yeni başlayan kullanıcılar genellikle daha 
        fazla deneme-yanılma yapar.
        
        <b>Risk Yönetimi</b>, operasyonel güvenliğin (OPSEC) sayısal karşılığıdır. Düşük risk skoru, saldırganın 
        tespit edilmeden ilerleyebildiğini; savunmacının ise gereksiz alarm üretmediğini gösterir. Yüksek risk 
        skoru, saldırgan için yakalanma tehlikesini, savunmacı için ise yanlış pozitif oranının yüksek olduğunu 
        ifade eder. Profesyonel bir siber güvenlik uzmanı, riski sürekli olarak kabul edilebilir seviyede tutabilmelidir.
        
        <b>Hız metriği</b>, görevi ne kadar sürede tamamladığınızı değerlendirir. Ancak hız, asla güvenlik ve 
        doğruluğun önüne geçmemelidir. Gerçek bir sızma testinde veya olay müdahalesinde, aceleyle alınan 
        kararlar felaketle sonuçlanabilir. Bu nedenle ideal hız, güvenlik ve etkinlik dengesinin kurulduğu noktadır.
        
        <b>Başarı Oranı</b>, tüm bu metriklerin birleşik bir göstergesidir. Hedefe ulaşıp ulaşmadığınızı, 
        bunu yaparken ne kadar temiz çalıştığınızı ve operasyonel güvenliği ne ölçüde koruduğunuzu yansıtır. 
        Zaman içinde bu dört metrikteki gelişiminizi takip ederek, hangi alanlarda güçlü olduğunuzu ve 
        hangi alanlarda gelişmeniz gerektiğini somut verilerle görebilirsiniz.
        </div>
        """, unsafe_allow_html=True)

# ============================================
# SALDIRI YOĞUNLUK ISI HARİTASI (Attack Intensity Heatmap)
# ============================================
def render_attack_heatmap(scenario_id):
    """Zaman içinde saldırı yoğunluğunu ısı haritası olarak gösterir"""
    
    # Hedef sistemler ve zaman dilimleri
    target_systems = ['Web Sunucusu', 'Veritabanı', 'DNS', 'E-posta', 'Dosya Sunucusu', 
                      'AD Controller', 'VPN Gateway', 'Load Balancer', 'API Gateway', 'Backup Server']
    
    time_slots = [f'{h:02d}:00' for h in range(0, 24, 2)]  # 2 saatlik dilimler
    
    # Senaryo numarasına göre yoğunluk deseni oluştur
    scenario_num = int(scenario_id[0]) if scenario_id[0].isdigit() else 1
    
    np.random.seed(scenario_num * 42)  # Tutarlı ama senaryoya özel veri
    
    # Farklı saldırı desenleri
    if scenario_num <= 3:
        # Düşük-orta yoğunluklu, çalışma saatlerinde artan
        base = np.random.randint(5, 30, size=(len(target_systems), len(time_slots)))
        for i in range(len(target_systems)):
            for j in range(len(time_slots)):
                if 8 <= j * 2 <= 18:  # Çalışma saatleri
                    base[i][j] += np.random.randint(10, 30)
    elif scenario_num <= 6:
        # Yüksek yoğunluklu, dalgalı
        base = np.random.randint(15, 60, size=(len(target_systems), len(time_slots)))
        for i in range(len(target_systems)):
            wave = np.sin(np.linspace(0, 3*np.pi, len(time_slots))) * 20
            base[i] = base[i] + wave.astype(int)
    else:
        # Kritik seviye, sürekli yüksek
        base = np.random.randint(30, 95, size=(len(target_systems), len(time_slots)))
        for i in range(len(target_systems)):
            spike_positions = np.random.choice(len(time_slots), 3, replace=False)
            for pos in spike_positions:
                base[i][pos] = 100
    
    # 0-100 arasına sıkıştır
    intensity_data = np.clip(base, 0, 100)
    
    # Isı haritası
    fig = go.Figure(data=go.Heatmap(
        z=intensity_data,
        x=time_slots,
        y=target_systems,
        colorscale=[
            [0.0, '#0a1628'],      # Koyu lacivert (sıfır aktivite)
            [0.15, '#1a3350'],     # Koyu mavi
            [0.3, '#4f8bc9'],      # Orta mavi
            [0.5, '#ffaa00'],      # Turuncu (orta yoğunluk)
            [0.7, '#ff6b35'],      # Koyu turuncu
            [0.85, '#ff4444'],     # Kırmızı (yüksek)
            [1.0, '#cc0000'],      # Koyu kırmızı (kritik)
        ],
        colorbar=dict(
            title=dict(text='Yoğunluk %', font=dict(color='#e0e0e0', size=10)),
            tickfont=dict(color='#e0e0e0', size=9),
            thickness=10,
            len=0.8,
            outlinewidth=1,
            outlinecolor='#2d4a6e',
            bgcolor='rgba(0,0,0,0.3)'
        ),
        hovertemplate='<b>%{y}</b><br>Saat: %{x}<br>Yoğunluk: %{z}%%<extra></extra>',
        xgap=2,
        ygap=2
    ))
    
    fig.update_layout(
        title=dict(
            text='🔥 SALDIRI YOĞUNLUK ISI HARİTASI (24 Saat)',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=380,
        margin=dict(t=40, b=10, l=10, r=10),
        xaxis=dict(
            title='Saat Dilimi',
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=9),
            side='bottom'
        ),
        yaxis=dict(
            title='Hedef Sistem',
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=9),
            autorange='reversed'
        )
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 SALDIRI YOĞUNLUK ISI HARİTASI NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Saldırı Yoğunluk Isı Haritası (Attack Intensity Heatmap)</b>, siber güvenlik operasyon 
        merkezlerinde (SOC) kullanılan en güçlü analitik görselleştirme araçlarından biridir. Bu grafik, 
        birden fazla hedef sistem üzerindeki saldırı yoğunluğunu zamana bağlı olarak renk kodlamasıyla 
        gösterir. Yatay eksen 24 saatlik zaman dilimini, dikey eksen ise korunan hedef sistemleri temsil 
        eder. Her hücrenin rengi, o sistemde o saat diliminde tespit edilen saldırı yoğunluğunu gösterir: 
        koyu mavi tonları düşük aktiviteyi, turuncu ve kırmızı tonları ise yüksek ve kritik seviyedeki 
        saldırıları işaret eder.
        
        <b>Zamansal desen analizi</b>, bu görselleştirmenin en değerli kullanım alanlarından biridir. 
        Isı haritası sayesinde, saldırıların günün hangi saatlerinde yoğunlaştığı, hangi sistemlerin 
        daha sık hedef alındığı ve saldırı dalgalarının nasıl yayıldığı anında tespit edilebilir. 
        Örneğin, çalışma saatlerinde (08:00-18:00) web sunucusuna yönelik saldırılarda artış 
        gözlemlenmesi, saldırganların meşru trafik içine gizlenmeye çalıştığını gösterebilir. 
        Gece saatlerinde veritabanı sunucusuna yönelik yoğun saldırılar ise, içeriden bir tehdit 
        veya otomatik bir tarama botunun varlığına işaret edebilir.
        
        <b>Renk skalası</b>, saldırı yoğunluğunun sezgisel olarak anlaşılmasını sağlar. Koyu 
        lacivertten (%0-15) başlayarak, mavi (%15-30), turuncu (%30-70) ve kırmızıya (%70-100) 
        doğru ilerleyen geçiş, düşük, orta, yüksek ve kritik seviyeleri net bir şekilde ayırır. 
        Bu renk kodlaması, SOC analistlerinin dikkatini anında en kritik bölgelere çekerek 
        hızlı müdahale imkanı sağlar.
        
        <b>Kapasite planlaması ve kaynak tahsisi</b> açısından da ısı haritası kritik öneme 
        sahiptir. Hangi sistemlerin hangi saatlerde daha fazla saldırı altında olduğunu bilmek, 
        güvenlik personelinin vardiya planlamasından, otomatik ölçeklendirme politikalarına 
        kadar birçok operasyonel kararı doğrudan etkiler. Ayrıca, uzun dönemli trend analizi 
        için geçmiş verilerle karşılaştırma yapıldığında, saldırı desenlerindeki değişimler 
        ve yeni tehdit vektörlerinin ortaya çıkışı da tespit edilebilir hale gelir.
        </div>
        """, unsafe_allow_html=True)

# ============================================
# SERVİS BAĞIMLILIK GRAFİĞİ (Service Dependency Graph)
# ============================================
def render_service_dependency_graph(scenario_id):
    """Ağdaki servislerin birbirine bağımlılığını düğüm-bağlantı diyagramı olarak gösterir"""
    
    # Servis düğümleri tanımla
    services = {
        'WEB': {'name': 'Web Sunucusu', 'type': 'frontend', 'ip': '10.0.1.10', 'critical': True},
        'APP': {'name': 'Uygulama Sunucusu', 'type': 'backend', 'ip': '10.0.2.10', 'critical': True},
        'DB': {'name': 'Veritabanı (MySQL)', 'type': 'database', 'ip': '10.0.3.10', 'critical': True},
        'CACHE': {'name': 'Redis Cache', 'type': 'cache', 'ip': '10.0.2.20', 'critical': False},
        'MQ': {'name': 'Message Queue', 'type': 'messaging', 'ip': '10.0.2.30', 'critical': False},
        'DNS': {'name': 'DNS Sunucusu', 'type': 'infra', 'ip': '10.0.4.10', 'critical': True},
        'AD': {'name': 'Active Directory', 'type': 'auth', 'ip': '10.0.4.20', 'critical': True},
        'LB': {'name': 'Load Balancer', 'type': 'infra', 'ip': '10.0.1.5', 'critical': True},
        'FW': {'name': 'Güvenlik Duvarı', 'type': 'security', 'ip': '10.0.0.1', 'critical': True},
        'LOG': {'name': 'Log Sunucusu', 'type': 'monitoring', 'ip': '10.0.5.10', 'critical': False},
    }
    
    # Bağımlılık bağlantıları (hangi servis hangisine bağımlı)
    dependencies = [
        ('FW', 'LB'), ('LB', 'WEB'), ('WEB', 'APP'), ('APP', 'DB'),
        ('APP', 'CACHE'), ('APP', 'MQ'), ('WEB', 'DNS'), ('APP', 'AD'),
        ('AD', 'DNS'), ('DB', 'AD'), ('LOG', 'APP'), ('LOG', 'DB'),
        ('LOG', 'FW'), ('MQ', 'DB')
    ]
    
    # NetworkX ile grafik oluştur
    G = nx.DiGraph()
    
    for node_id, node_data in services.items():
        G.add_node(node_id, **node_data)
    
    for src, dst in dependencies:
        G.add_edge(src, dst)
    
    # Hiyerarşik yerleşim
    pos = nx.spring_layout(G, seed=42, k=2.5, iterations=50)
    
    # Kenar çizimleri
    edge_traces = []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        
        # Bağımlılık yönü (ok başı)
        edge_traces.append(go.Scatter(
            x=[x0, x1], y=[y0, y1],
            mode='lines+markers',
            line=dict(color='#4f8bc9', width=1.5),
            marker=dict(size=0, symbol='arrow', angleref='previous'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Düğüm çizimleri
    node_x, node_y, node_text, node_colors, node_sizes = [], [], [], [], []
    
    type_colors = {
        'frontend': '#00ff41', 'backend': '#00b4d8', 'database': '#ff6b35',
        'cache': '#ffaa00', 'messaging': '#c77dff', 'infra': '#4f8bc9',
        'auth': '#ff4444', 'security': '#ff4444', 'monitoring': '#888888'
    }
    
    type_icons = {
        'frontend': '🌐', 'backend': '⚙️', 'database': '🗄️', 'cache': '⚡',
        'messaging': '📨', 'infra': '🔧', 'auth': '🔐', 'security': '🛡️',
        'monitoring': '📊'
    }
    
    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        data = G.nodes[node]
        
        color = type_colors.get(data['type'], '#4f8bc9')
        icon = type_icons.get(data['type'], '●')
        
        size = 35 if data['critical'] else 25
        
        node_text.append(
            f"<b>{icon} {data['name']}</b><br>"
            f"IP: {data['ip']}<br>"
            f"Tip: {data['type'].upper()}<br>"
            f"{'🔴 Kritik' if data['critical'] else '🟡 Destek'}"
        )
        node_colors.append(color)
        node_sizes.append(size)
    
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=[G.nodes[n]['name'] for n in G.nodes()],
        textposition='top center',
        hovertext=node_text,
        hoverinfo='text',
        marker=dict(
            size=node_sizes,
            color=node_colors,
            line=dict(width=2, color='#ffffff'),
            symbol='circle'
        ),
        textfont=dict(size=9, color='#e0e0e0')
    )
    
    fig = go.Figure(data=edge_traces + [node_trace])
    
    fig.update_layout(
        title=dict(
            text='🕸️ SERVİS BAĞIMLILIK GRAFİĞİ',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        showlegend=False,
        hovermode='closest',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=420,
        margin=dict(t=40, b=10, l=10, r=10),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 SERVİS BAĞIMLILIK GRAFİĞİ NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Servis Bağımlılık Grafiği (Service Dependency Graph)</b>, karmaşık IT altyapılarının 
        görselleştirilmesinde kullanılan vazgeçilmez bir mimari analiz aracıdır. Bu yönlü çizge 
        (directed graph), ağdaki her bir servisin birbirine olan bağımlılıklarını düğümler (nodes) 
        ve yönlü bağlantılar (edges) aracılığıyla gösterir. Her düğüm bir servisi temsil eder: 
        web sunucusu, uygulama sunucusu, veritabanı, önbellek, mesaj kuyruğu, DNS, Active Directory, 
        yük dengeleyici, güvenlik duvarı ve log sunucusu gibi kritik bileşenler.
        
        <b>Düğüm renkleri ve boyutları</b>, servislerin tipini ve kritiklik seviyesini yansıtır. 
        Yeşil frontend servisleri, mavi backend servisleri, turuncu veritabanlarını, mor mesajlaşma 
        sistemlerini, kırmızı ise güvenlik ve kimlik doğrulama servislerini gösterir. Büyük düğümler 
        kritik servisleri (çökmesi durumunda tüm sistemi etkileyen), küçük düğümler ise destek 
        servislerini temsil eder. Oklar, bağımlılık yönünü gösterir: okun geldiği servis, 
        okun gösterdiği servise bağımlıdır.
        
        <b>Bağımlılık zinciri analizi</b>, bu grafiğin en güçlü kullanım alanıdır. Örneğin, 
        güvenlik duvarının çökmesi durumunda tüm dış erişimin kesileceğini, Active Directory'nin 
        devre dışı kalması halinde kimlik doğrulama gerektiren tüm servislerin çalışmayacağını 
        veya veritabanının çökmesiyle uygulama sunucusunun da işlevsiz kalacağını anında görebilirsiniz. 
        Bu, risk değerlendirmesi, felaket kurtarma planlaması ve güvenlik önceliklendirmesi için 
        kritik içgörüler sağlar.
        
        <b>Saldırı yüzeyi haritalaması</b> açısından da bağımlılık grafiği eşsizdir. Bir saldırgan 
        hangi servisi ele geçirirse, bağımlılık zinciri boyunca hangi diğer servislere erişebileceğini 
        görebilirsiniz. Örneğin, Redis cache sunucusunu ele geçiren bir saldırgan, uygulama sunucusu 
        üzerinden veritabanına kadar ilerleyebilir. Bu nedenle, bağımlılık grafiği hem savunma 
        stratejilerinin belirlenmesinde hem de sızma testi rotalarının planlanmasında kullanılır.
        </div>
        """, unsafe_allow_html=True)

# ============================================
# SALDIRI VEKTÖR DAĞILIMI (Attack Vector Distribution)
# ============================================
def render_attack_vector_distribution(scenario_id):
    """Kullanılan saldırı vektörlerinin pasta/donut grafik ile dağılımını gösterir"""
    
    scenario_num = int(scenario_id[0]) if scenario_id[0].isdigit() else 1
    
    # Seviyeye göre saldırı vektörü dağılımı
    if scenario_num <= 2:
        vectors = {
            'Port Tarama': 35,
            'Paket Gönderme': 25,
            'SSH Brute-Force': 10,
            'HTTP Exploit': 15,
            'DNS Sorgulama': 15
        }
        colors = ['#4f8bc9', '#5a9ed4', '#ff6b35', '#ff4444', '#ffaa00']
    elif scenario_num <= 4:
        vectors = {
            'HTTP Flood': 25,
            'SYN Flood': 20,
            'UDP Flood': 15,
            'DNS Amp': 15,
            'Slowloris': 10,
            'Diğer': 15
        }
        colors = ['#ff4444', '#ff6b35', '#ffaa00', '#ffd700', '#4f8bc9', '#888888']
    elif scenario_num <= 6:
        vectors = {
            'OSINT Keşif': 20,
            'Spear-Phishing': 18,
            'SQL Injection': 15,
            'Yetki Yükseltme': 12,
            'Yanal Hareket': 15,
            'Veri Sızdırma': 10,
            'Diğer': 10
        }
        colors = ['#4f8bc9', '#ffaa00', '#ff4444', '#ff6b35', '#c77dff', '#00bfa5', '#888888']
    elif scenario_num <= 8:
        vectors = {
            'Tersine Müh.': 22,
            'Malware Analizi': 18,
            'Kod Enjeksiyonu': 16,
            'Kernel Exploit': 14,
            'Firmware Mod': 12,
            'Rootkit': 10,
            'Diğer': 8
        }
        colors = ['#ff4444', '#ff6b35', '#c77dff', '#ffaa00', '#00b4d8', '#ff0000', '#888888']
    else:
        vectors = {
            'Sosyal Müh.': 25,
            'Phishing': 20,
            'Fiziksel Sızma': 15,
            'Zero-Day': 12,
            'APT Operasyonu': 18,
            'Diğer': 10
        }
        colors = ['#ffaa00', '#ff6b35', '#ff4444', '#ff0000', '#c77dff', '#888888']
    
    # Donut grafik
    fig = go.Figure(data=go.Pie(
        labels=list(vectors.keys()),
        values=list(vectors.values()),
        hole=0.45,
        marker=dict(
            colors=colors,
            line=dict(color='rgba(0,0,0,0.5)', width=1.5)
        ),
        textinfo='label+percent',
        textposition='outside',
        textfont=dict(size=10, color='#e0e0e0'),
        hoverinfo='label+value+percent',
        hovertemplate='<b>%{label}</b><br>Kullanım: %{value} kez<br>Oran: %{percent}<extra></extra>',
        pull=[0.05] * len(vectors),  # Hafif ayırma efekti
        sort=False
    ))
    
    # Ortadaki metin
    fig.add_annotation(
        text=f'<b>Toplam<br>Vektör</b>',
        x=0.5, y=0.5,
        font=dict(size=14, color='#e0e0e0'),
        showarrow=False
    )
    
    fig.update_layout(
        title=dict(
            text='📊 SALDIRI VEKTÖR DAĞILIMI',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=380,
        margin=dict(t=40, b=10, l=30, r=30),
        showlegend=True,
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=-0.15,
            xanchor='center',
            x=0.5,
            font=dict(size=9, color='#e0e0e0')
        )
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 SALDIRI VEKTÖR DAĞILIMI NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Saldırı Vektör Dağılımı (Attack Vector Distribution)</b>, bir saldırganın veya savunmacının 
        hangi yöntemlere ne sıklıkla başvurduğunu analiz etmek için kullanılan temel bir güvenlik 
        metriğidir. Bu donut (halka) grafik, kullanılan saldırı tekniklerinin oransal dağılımını 
        göstererek, hangi vektörlerin daha baskın olduğunu, hangilerinin ihmal edildiğini ve 
        genel saldırı stratejisinin profilini ortaya çıkarır.
        
        <b>Renk kodlaması</b>, her saldırı vektörünün risk seviyesiyle ilişkilendirilmiştir. 
        Kırmızı ve turuncu tonları yüksek riskli, doğrudan sisteme zarar verebilecek vektörleri; 
        mavi tonları keşif ve bilgi toplama amaçlı düşük profilli vektörleri; mor ve yeşil tonları 
        ise özel yetenek gerektiren ileri seviye teknikleri temsil eder. Bu renk şeması, 
        güvenlik ekiplerinin dikkatini en kritik alanlara yönlendirmek için tasarlanmıştır.
        
        <b>Seviye bazlı dağılım farklılıkları</b>, öğrenme yolculuğunun doğal bir yansımasıdır. 
        Başlangıç seviyesinde (Seviye 1-2) port tarama ve temel exploit'ler baskınken, orta 
        seviyelerde (Seviye 3-6) DDoS, SQL enjeksiyonu ve sosyal mühendislik gibi daha sofistike 
        vektörler devreye girer. İleri seviyelerde (Seviye 7-10) ise tersine mühendislik, 
        zero-day araştırması ve APT operasyonları gibi en karmaşık teknikler öne çıkar.
        
        <b>Savunma stratejisi optimizasyonu</b> için bu dağılım hayati önem taşır. Hangi saldırı 
        vektörlerinin daha sık kullanıldığını bilmek, savunma kaynaklarının önceliklendirilmesini 
        sağlar. Örneğin, HTTP tabanlı saldırıların baskın olduğu bir profilde WAF yatırımı 
        öncelik kazanırken; sosyal mühendisliğin yoğun olduğu profillerde çalışan eğitimi 
        ve farkındalık programları daha kritik hale gelir. Bu grafik aynı zamanda, 
        saldırganın taktik tercihlerini anlamak ve gelecekteki saldırı vektörlerini 
        tahmin etmek için de kullanılabilir.
        </div>
        """, unsafe_allow_html=True)

# ============================================
# OLAY ZAMAN ÇİZELGESİ (Incident Timeline)
# ============================================
def render_incident_timeline(scenario_id):
    """Saldırı olaylarını Gantt benzeri zaman çizelgesinde gösterir"""
    
    # MITRE ATT&CK fazlarına göre örnek olay zaman çizelgesi
    timeline_phases = {
        "Keşif": {"start": 0, "duration": 15, "color": "#4f8bc9", "icon": "🔍"},
        "Silahlanma": {"start": 12, "duration": 10, "color": "#5a9ed4", "icon": "🔧"},
        "Teslimat": {"start": 20, "duration": 8, "color": "#ffaa00", "icon": "📧"},
        "İstismar": {"start": 26, "duration": 12, "color": "#ff6b35", "icon": "💥"},
        "Kurulum": {"start": 35, "duration": 10, "color": "#e85d28", "icon": "📌"},
        "C2": {"start": 42, "duration": 20, "color": "#cc3700", "icon": "📡"},
        "Hedef": {"start": 55, "duration": 15, "color": "#ff4444", "icon": "🎯"},
    }
    
    # Seviyeye göre fazları filtrele (düşük seviyelerde tüm fazlar gösterilmez)
    scenario_num = int(scenario_id[0]) if scenario_id[0].isdigit() else 1
    
    if scenario_num <= 2:
        active_phases = ["Keşif", "Teslimat", "İstismar"]
    elif scenario_num <= 4:
        active_phases = ["Keşif", "Silahlanma", "Teslimat", "İstismar", "Kurulum"]
    elif scenario_num <= 6:
        active_phases = ["Keşif", "Silahlanma", "Teslimat", "İstismar", "Kurulum", "C2"]
    else:
        active_phases = list(timeline_phases.keys())
    
    # Zaman çizelgesi oluştur
    fig = go.Figure()
    
    for i, phase in enumerate(active_phases):
        phase_data = timeline_phases[phase]
        
        # Yatay bar
        fig.add_trace(go.Bar(
            name=phase,
            x=[phase_data['duration']],
            y=[phase],
            orientation='h',
            marker=dict(
                color=phase_data['color'],
                line=dict(color='rgba(255,255,255,0.3)', width=1)
            ),
            text=f"{phase_data['icon']} {phase}",
            textposition='inside',
            textfont=dict(color='#fff', size=10),
            hovertext=f"{phase}: {phase_data['duration']} dakika<br>Başlangıç: +{phase_data['start']} dk",
            hoverinfo='text',
            base=phase_data['start'],
            width=0.6
        ))
    
    fig.update_layout(
        title=dict(
            text='⏱️ SALDIRI OLAY ZAMAN ÇİZELGESİ',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        barmode='stack',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='#e0e0e0',
        height=280,
        margin=dict(t=40, b=10, l=10, r=10),
        showlegend=False,
        xaxis=dict(
            title='Dakika',
            showgrid=True,
            gridcolor='rgba(255,255,255,0.08)',
            color='#888888',
            range=[0, 75],
            tickfont=dict(size=9)
        ),
        yaxis=dict(
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=10),
            categoryorder='array',
            categoryarray=list(reversed(active_phases))
        ),
        bargap=0.3
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 OLAY ZAMAN ÇİZELGESİ NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Olay zaman çizelgesi (Incident Timeline)</b>, siber güvenlik olay müdahalesinin (Incident Response) 
        en kritik görselleştirme araçlarından biridir. Bu grafik, bir siber saldırının tüm yaşam döngüsünü 
        kronolojik sırayla göstererek, saldırının nasıl geliştiğini, hangi aşamaların ne kadar sürdüğünü 
        ve kritik dönüm noktalarının nerede olduğunu anlamanızı sağlar. Her yatay çubuk, MITRE ATT&CK 
        framework'ünde tanımlanan bir saldırı fazını temsil eder.
        
        <b>Keşif aşaması</b>, saldırganın hedef hakkında bilgi topladığı, açık portları taradığı, çalışan 
        profillerini çıkardığı ve potansiyel zafiyetleri belirlediği kritik bir ön hazırlık dönemidir. 
        Bu aşama ne kadar uzun ve detaylı olursa, sonraki aşamaların başarı şansı o kadar artar. Profesyonel 
        APT grupları, keşif aşamasına haftalar hatta aylar ayırabilir.
        
        <b>Silahlanma ve Teslimat aşamaları</b>, saldırganın keşif verilerini kullanarak özel bir saldırı 
        aracı hazırladığı ve bunu hedefe ulaştırdığı evrelerdir. Bu aşamalarda sosyal mühendislik, 
        spear-phishing, watering hole saldırıları veya tedarik zinciri istismarı gibi teknikler kullanılır. 
        Zaman çizelgesinde bu iki aşamanın yakınlığı, saldırganın hazırlık kalitesini gösterir.
        
        <b>İstismar ve Kurulum</b>, saldırganın hedef sistemde kod çalıştırdığı ve kalıcılık sağladığı 
        en kritik anlardır. Başarılı bir istismar, saldırgana sistem üzerinde kontrol sağlarken; kalıcılık 
        mekanizması, bu kontrolün sürdürülebilir olmasını garanti eder. Zaman çizelgesinde bu aşamaların 
        süresi, saldırganın yetenek seviyesini yansıtır.
        
        <b>Komuta Kontrol (C2) ve Hedef aşamaları</b>, saldırının amacına ulaştığı son evrelerdir. 
        C2 kanalı üzerinden saldırgan talimatlar gönderir, veri sızdırır veya yanal hareket eder. 
        Hedef aşamasında ise nihai amaç gerçekleştirilir: veri çalma, sistem şifreleme veya sabotaj. 
        Bu zaman çizelgesi, savunmacılara hangi aşamada müdahale etmeleri gerektiği konusunda 
        kritik içgörüler sağlar ve olay müdahale ekiplerinin kaynak planlamasına yardımcı olur.
        </div>
        """, unsafe_allow_html=True)

# ============================================
# CANLI SALDIRI HARİTASI (World Attack Map)
# ============================================
def render_world_attack_map(scenario_id):
    """Dünya haritası üzerinde saldırı kaynak ve hedeflerini gösterir"""
    
    # Saldırı verileri (sabit lokasyonlar - gerçek dünyada API'den alınır)
    attack_sources = [
        {"lat": 55.7558, "lon": 37.6173, "city": "Moskova", "country": "Rusya", "intensity": 85},
        {"lat": 39.9042, "lon": 116.4074, "city": "Pekin", "country": "Çin", "intensity": 70},
        {"lat": 37.5665, "lon": 126.9780, "city": "Seul", "country": "Güney Kore", "intensity": 45},
        {"lat": 35.6762, "lon": 139.6503, "city": "Tokyo", "country": "Japonya", "intensity": 30},
        {"lat": 1.3521, "lon": 103.8198, "city": "Singapur", "country": "Singapur", "intensity": 55},
        {"lat": 52.3676, "lon": 4.9041, "city": "Amsterdam", "country": "Hollanda", "intensity": 40},
        {"lat": 40.7128, "lon": -74.0060, "city": "New York", "country": "ABD", "intensity": 50},
        {"lat": -23.5505, "lon": -46.6333, "city": "São Paulo", "country": "Brezilya", "intensity": 35},
    ]
    
    targets = [
        {"lat": 41.0082, "lon": 28.9784, "city": "İstanbul", "country": "Türkiye"},
        {"lat": 39.9334, "lon": 32.8597, "city": "Ankara", "country": "Türkiye"},
        {"lat": 51.5074, "lon": -0.1278, "city": "Londra", "country": "İngiltere"},
        {"lat": 48.8566, "lon": 2.3522, "city": "Paris", "country": "Fransa"},
    ]
    
    # Hedef noktalar
    target_lats = [t['lat'] for t in targets]
    target_lons = [t['lon'] for t in targets]
    target_texts = [f"{t['city']}, {t['country']}<br>🔵 HEDEF" for t in targets]
    
    # Saldırı kaynakları
    source_lats = [s['lat'] for s in attack_sources]
    source_lons = [s['lon'] for s in attack_sources]
    source_texts = [f"{s['city']}, {s['country']}<br>🔴 SALDIRGAN<br>Yoğunluk: %{s['intensity']}" for s in attack_sources]
    source_sizes = [s['intensity'] * 0.3 for s in attack_sources]
    
    fig = go.Figure()
    
    # Hedefler
    fig.add_trace(go.Scattergeo(
        lon=target_lons,
        lat=target_lats,
        text=target_texts,
        mode='markers',
        marker=dict(
            size=12,
            color='#00b4d8',
            line=dict(width=2, color='#fff'),
            symbol='circle'
        ),
        name='Hedefler',
        hoverinfo='text'
    ))
    
    # Saldırı kaynakları
    fig.add_trace(go.Scattergeo(
        lon=source_lons,
        lat=source_lats,
        text=source_texts,
        mode='markers',
        marker=dict(
            size=source_sizes,
            color='#ff4444',
            line=dict(width=1.5, color='#ff8888'),
            symbol='triangle-up'
        ),
        name='Saldırganlar',
        hoverinfo='text'
    ))
    
    # Saldırı çizgileri (her kaynaktan İstanbul'a)
    for source in attack_sources[:4]:  # İlk 4 saldırganı göster
        fig.add_trace(go.Scattergeo(
            lon=[source['lon'], targets[0]['lon']],
            lat=[source['lat'], targets[0]['lat']],
            mode='lines',
            line=dict(
                width=source['intensity'] * 0.015,
                color=f'rgba(255,68,68,{source["intensity"]/200})'
            ),
            opacity=0.5,
            showlegend=False,
            hoverinfo='none'
        ))
    
    fig.update_layout(
        title=dict(
            text='🌍 CANLI SİBER SALDIRI HARİTASI',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        geo=dict(
            projection_type='natural earth',
            showland=True,
            landcolor='#1a2332',
            coastlinecolor='#2d4a6e',
            countrycolor='#2d4a6e',
            lakecolor='#0a1628',
            oceancolor='#0a1628',
            bgcolor='rgba(0,0,0,0)',
            showcountries=True,
            showocean=True,
            showlakes=True,
            subunitcolor='#2d4a6e',
            resolution=50
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=350,
        margin=dict(t=40, b=10, l=10, r=10),
        showlegend=True,
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=-0.05,
            xanchor='center',
            x=0.5,
            font=dict(size=10, color='#e0e0e0')
        )
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 CANLI SALDIRI HARİTASI NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Canlı Siber Saldırı Haritası (Cyber Attack Map)</b>, siber tehditlerin coğrafi boyutunu 
        görselleştiren, gerçek zamanlı bir durumsal farkındalık aracıdır. Bu harita, dünya üzerindeki 
        saldırı kaynaklarını <span style="color:#ff4444;">kırmızı üçgenler</span> ile, hedef sistemleri 
        ise <span style="color:#00b4d8;">mavi daireler</span> ile gösterir. Noktalar arasındaki çizgiler, 
        saldırı trafiğinin akış yönünü ve yoğunluğunu temsil eder; çizgi ne kadar kalınsa, trafik 
        hacmi o kadar yüksektir.
        
        <b>Coğrafi tehdit istihbaratı</b>, modern siber güvenlik operasyonlarının vazgeçilmez bir 
        bileşenidir. Saldırıların hangi ülkelerden kaynaklandığını bilmek, savunma stratejilerinin 
        şekillendirilmesinde kritik rol oynar. Örneğin, belirli bir ülkeden gelen saldırılarda 
        ani bir artış tespit edilirse, o bölgeden gelen tüm trafiğe geçici olarak daha sıkı 
        filtreleme uygulanabilir. Bu, coğrafi IP engelleme (geo-blocking) stratejisinin temelidir.
        
        <b>Harita üzerindeki her nokta</b>, gerçek dünyadaki siber tehdit istihbaratı verilerini 
        temsil eder. Kırmızı üçgenler, bilinen saldırgan altyapılarını, botnet komuta kontrol 
        sunucularını veya APT gruplarının operasyon merkezlerini gösterir. Mavi daireler ise 
        kurban sistemleri, hedef alınan veri merkezlerini veya kritik altyapı tesislerini işaret eder.
        
        <b>Yoğunluk göstergeleri</b>, her saldırı kaynağının aktiflik seviyesini yüzde olarak 
        gösterir. Yüksek yoğunluklu kaynaklar, büyük ölçekli botnet'leri veya yoğun DDoS 
        saldırılarını temsil ederken; düşük yoğunluklu kaynaklar, bireysel saldırganları 
        veya düşük profilli tarama aktivitelerini gösterir. Bu görselleştirme, SOC analistlerinin 
        tehditleri önceliklendirmesine ve kaynaklarını en kritik saldırılara yönlendirmesine 
        yardımcı olur. Ayrıca, yönetici özetlerinde ve brifinglerde kullanılmak üzere 
        etkileyici bir görsel sunum sağlar.
        </div>
        """, unsafe_allow_html=True)


# ============================================
# GÜVENLİK AÇIĞI MATRİSİ (Vulnerability Matrix)
# ============================================
def render_vulnerability_matrix(scenario_id):
    """Sistemler ve zafiyetler arasındaki ilişkiyi matris formatında gösterir"""
    
    scenario_num = int(scenario_id[0]) if scenario_id[0].isdigit() else 1
    
    # Sistemler ve zafiyetler
    systems = ['Web Sunucusu', 'Veritabanı', 'Uygulama', 'DNS', 'AD Controller', 
               'Dosya Sunucusu', 'E-posta', 'VPN Gateway']
    
    vulnerabilities = [
        {'name': 'SQL Injection', 'cvss': 8.5, 'type': 'Web'},
        {'name': 'XSS (Stored)', 'cvss': 7.2, 'type': 'Web'},
        {'name': 'Buffer Overflow', 'cvss': 9.0, 'type': 'System'},
        {'name': 'Privilege Escalation', 'cvss': 8.8, 'type': 'System'},
        {'name': 'Misconfiguration', 'cvss': 5.5, 'type': 'Config'},
        {'name': 'Zero-Day (RCE)', 'cvss': 10.0, 'type': 'Critical'},
        {'name': 'Weak Credentials', 'cvss': 6.8, 'type': 'Auth'},
        {'name': 'Unpatched CVE', 'cvss': 7.5, 'type': 'Patch'},
    ]
    
    # Matris verisi (hangi sistemde hangi zafiyet var)
    np.random.seed(scenario_num * 99)
    matrix_data = np.random.randint(0, 3, size=(len(systems), len(vulnerabilities)))
    
    # Risk seviyesi renkleri
    risk_colors = [
        [0.0, '#0a1628'],     # 0: Zafiyet yok
        [0.33, '#1a3350'],    # 1: Düşük risk
        [0.66, '#4f8bc9'],    # 2: Orta risk
        [1.0, '#ff4444'],     # 3: Yüksek risk (ekstra)
    ]
    
    # Bazı hücreleri yüksek risk yap
    for i in range(len(systems)):
        for j in range(len(vulnerabilities)):
            if vulnerabilities[j]['cvss'] >= 9.0 and np.random.random() < 0.3:
                matrix_data[i][j] = 3  # Kritik
    
    fig = go.Figure(data=go.Heatmap(
        z=matrix_data,
        x=[v['name'] for v in vulnerabilities],
        y=systems,
        colorscale=risk_colors,
        colorbar=dict(
            title=dict(text='Risk', font=dict(color='#e0e0e0', size=10)),
            ticktext=['Yok', 'Düşük', 'Orta', 'Yüksek'],
            tickvals=[0, 1, 2, 3],
            tickfont=dict(color='#e0e0e0', size=9),
            thickness=10,
            len=0.8,
            outlinewidth=1,
            outlinecolor='#2d4a6e',
            bgcolor='rgba(0,0,0,0.3)'
        ),
        hovertemplate=(
            '<b>Sistem:</b> %{y}<br>'
            '<b>Zafiyet:</b> %{x}<br>'
            '<b>Risk:</b> %{z}<br>'
            '<extra></extra>'
        ),
        xgap=3,
        ygap=3,
        showscale=True
    ))
    
    # CVSS skorlarını üstte göster
    for i, vuln in enumerate(vulnerabilities):
        cvss_color = '#ff4444' if vuln['cvss'] >= 9.0 else '#ffaa00' if vuln['cvss'] >= 7.0 else '#4f8bc9'
        fig.add_annotation(
            x=vuln['name'],
            y=len(systems) + 0.3,
            text=f"CVSS: {vuln['cvss']}",
            showarrow=False,
            font=dict(size=7, color=cvss_color),
            xanchor='center'
        )
    
    fig.update_layout(
        title=dict(
            text='🎯 GÜVENLİK AÇIĞI MATRİSİ (Vulnerability Matrix)',
            font=dict(size=14, color='#e0e0e0'),
            x=0.5
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        margin=dict(t=50, b=10, l=10, r=10),
        xaxis=dict(
            title='Zafiyetler',
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=8),
            tickangle=-30,
            side='bottom'
        ),
        yaxis=dict(
            title='Sistemler',
            showgrid=False,
            color='#e0e0e0',
            tickfont=dict(size=9),
            autorange='reversed'
        )
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    # 200+ kelimelik açıklama
    with st.expander("📖 GÜVENLİK AÇIĞI MATRİSİ NEDİR?", expanded=False):
        st.markdown("""
        <div style="font-size:0.85rem;line-height:1.7;color:#d0d8e0;text-align:justify;">
        
        <b>Güvenlik Açığı Matrisi (Vulnerability Matrix)</b>, risk değerlendirmesi ve güvenlik 
        önceliklendirmesi için kullanılan profesyonel bir araçtır. Bu matris, yatay eksende 
        tespit edilen güvenlik zafiyetlerini, dikey eksende ise organizasyondaki sistemleri 
        gösterir. Her hücrenin rengi, o sistemde o zafiyetin oluşturduğu risk seviyesini 
        temsil eder: koyu lacivert risk olmadığını, açık mavi düşük riski, mavi orta riski, 
        kırmızı ise yüksek veya kritik riski gösterir.
        
        <b>CVSS (Common Vulnerability Scoring System) skorları</b>, her zafiyetin üstünde 
        gösterilir ve uluslararası standart bir risk derecelendirmesi sağlar. 0.0-3.9 arası 
        düşük, 4.0-6.9 arası orta, 7.0-8.9 arası yüksek ve 9.0-10.0 arası kritik olarak 
        sınıflandırılır. CVSS skoru, zafiyetin istismar edilebilirliği, etki alanı ve 
        gerektirdiği yetenek seviyesi gibi faktörleri birleştirerek hesaplanır.
        
        <b>Matrisin yoğunluğu</b>, organizasyonun genel güvenlik duruşu hakkında anında 
        fikir verir. Çok sayıda kırmızı hücre, acil müdahale gerektiren kritik bir durumu 
        işaret ederken; ağırlıklı olarak mavi ve lacivert hücreler, görece iyi yönetilen 
        bir güvenlik altyapısını gösterir. Bu görselleştirme, hangi sistemlerin en fazla 
        zafiyete sahip olduğunu ve hangi zafiyet türlerinin organizasyon genelinde yaygın 
        olduğunu anında tespit etmeyi sağlar.
        
        <b>Önceliklendirme ve kaynak tahsisi</b> için matris vazgeçilmezdir. Yüksek CVSS 
        skoruna sahip ve birden fazla sistemi etkileyen zafiyetler en üst öncelikli olarak 
        ele alınmalıdır. Örneğin, CVSS skoru 10.0 olan bir Zero-Day RCE zafiyeti tüm 
        sistemlerde kırmızı hücreler oluşturuyorsa, tüm diğer işler durdurulup bu zafiyetin 
        kapatılmasına odaklanılmalıdır. Matris aynı zamanda, yama yönetimi (patch management) 
        süreçlerinin etkinliğini ölçmek ve zaman içindeki iyileşmeyi takip etmek için 
        de kullanılabilir.
        </div>
        """, unsafe_allow_html=True)




# ============================================
# SAĞ PANEL FONKSİYONU (main() fonksiyonundan ÖNCE yapıştır)
# ============================================
def render_right_panel(scenario_id, level_num):
    """Sağ tarafta sabit kontrol paneli - Tüm profesyonel özellikler"""
           
    with st.container():
        
        # ============================================
        # 1. GÜVENLİK OLGUNLUK MODELİ
        # ============================================
        st.markdown("### 📊 GÜVENLİK OLGUNLUĞU")
        
        maturity_levels = [
            (1, 2, "Başlangıç", "Temel ağ ve paket kavramları"),
            (3, 4, "Temel", "IDS/IPS, güvenlik duvarı, şifreleme"),
            (5, 6, "Yapılandırılmış", "DDoS, sızma testi, APT temelleri"),
            (7, 8, "İleri", "Web saldırıları, tersine mühendislik"),
            (9, 10, "Uzman", "Sosyal mühendislik, full-scope operasyonlar"),
        ]
        
        current_maturity = 1
        current_desc = ""
        for i, (low, high, name, desc) in enumerate(maturity_levels):
            if level_num >= low and level_num <= high:
                current_maturity = i + 1
                current_desc = desc
                break
        
        maturity_progress = current_maturity * 20
        st.progress(maturity_progress / 100, text=f"Seviye {current_maturity}/5")
        
        for i, (low, high, name, desc) in enumerate(maturity_levels):
            maturity_num = i + 1
            if maturity_num < current_maturity:
                icon = "✅"
                color = "#4f8bc9"
            elif maturity_num == current_maturity:
                icon = "🔄"
                color = "#00ff41"
            else:
                icon = "🔒"
                color = "#555555"
            
            st.markdown(
                f'<span style="color:{color}; font-size:0.82rem;">{icon} L{maturity_num}: {name}</span>',
                unsafe_allow_html=True
            )
        
        if current_desc:
            st.caption(f"📌 {current_desc}")
        
        st.markdown("---")
        
        # ============================================
        # 2. YETENEK RADAR GRAFİĞİ
        # ============================================
        st.markdown("### 🎯 YETENEK HARİTASI")
        
        if level_num <= 2:
            radar_values = [70, 40, 20, 10, 30, 15]
        elif level_num <= 4:
            radar_values = [85, 65, 50, 30, 55, 35]
        elif level_num <= 6:
            radar_values = [90, 80, 70, 55, 75, 55]
        elif level_num <= 8:
            radar_values = [95, 90, 85, 75, 85, 70]
        else:
            radar_values = [98, 95, 95, 90, 95, 90]
        
        radar_categories = ['Keşif', 'Saldırı', 'Savunma', 'Analiz', 'Gizlilik', 'Mühendislik']
        
        radar_fig = go.Figure(data=go.Scatterpolar(
            r=radar_values,
            theta=radar_categories,
            fill='toself',
            fillcolor='rgba(0, 255, 65, 0.15)',
            line=dict(color='#00ff41', width=2),
            name='Yetenek Seviyesi'
        ))
        
        radar_fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    color='#888888',
                    gridcolor='rgba(255,255,255,0.1)',
                    tickfont=dict(size=8, color='#888888')
                ),
                angularaxis=dict(
                    color='#e0e0e0',
                    gridcolor='rgba(255,255,255,0.1)',
                    tickfont=dict(size=9, color='#e0e0e0')
                )
            ),
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(t=20, b=20, l=30, r=30),
            height=280
        )
        
        st.plotly_chart(radar_fig, use_container_width=True, config={'displayModeBar': False})
        
        st.markdown("---")
        
        # ============================================
        # 3. KPI DASHBOARD (Performans Metrikleri)
        # ============================================
        st.markdown("### 📈 PERFORMANS METRİKLERİ")
        
        gs = st.session_state.global_stats
        total_completed = len(gs['completed_scenarios'])
        success_rate = (gs['total_success'] / max(1, gs['total_attempts']) * 100) if gs['total_attempts'] > 0 else 0
        avg_risk = sum(gs['risk_history']) / max(1, len(gs['risk_history']))
        
        col_k1, col_k2 = st.columns(2)
        with col_k1:
            st.metric("Tamamlanan", f"{total_completed}/50")
            st.metric("Başarı Oranı", f"%{success_rate:.0f}")
        with col_k2:
            st.metric("Ortalama Risk", f"%{avg_risk:.0f}")
            st.metric("Toplam Deneme", gs['total_attempts'])
        
        # Gelişim trend grafiği
        if len(gs['risk_history']) >= 2:
            trend_fig = go.Figure()
            trend_fig.add_trace(go.Scatter(
                y=gs['risk_history'][-20:],
                mode='lines+markers',
                line=dict(color='#00ff41', width=2),
                marker=dict(color='#00ff41', size=6),
                name='Risk Trendi'
            ))
            trend_fig.update_layout(
                title="Risk Yönetim Trendi (Son 20)",
                height=150,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='#e0e0e0',
                margin=dict(t=30, b=10, l=20, r=10),
                xaxis=dict(showgrid=False, color='#888888'),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)', color='#888888', range=[0, 100])
            )
            st.plotly_chart(trend_fig, use_container_width=True, config={'displayModeBar': False})
        
        st.markdown("---")
        
        # ============================================
        # 4. MITRE ATT&CK ENTEGRASYONU
        # ============================================
        with st.expander("🔴 MITRE ATT&CK TEKNİKLERİ", expanded=False):
            
            mitre_techniques = {
                # Seviye 1
                "1A": [
                    ("T1046", "Network Service Discovery", "Keşif"),
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                ],
                "1B": [
                    ("T1562.004", "Disable or Modify System Firewall", "Savunma Atlatma"),
                    ("T1098", "Account Manipulation", "Kalıcılık"),
                ],
                "1C": [
                    ("T1557", "Adversary-in-the-Middle", "Kimlik Bilgisi Erişimi"),
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                ],
                "1D": [
                    ("T1048", "Exfiltration Over Alternative Protocol", "Sızdırma"),
                    ("T1071", "Application Layer Protocol", "Komuta Kontrol"),
                ],
                "1E": [
                    ("T1592.001", "Hardware Information Discovery", "Keşif"),
                    ("T1557.001", "LLMNR/NBT-NS Poisoning", "Kimlik Bilgisi Erişimi"),
                ],
                # Seviye 2
                "2A": [
                    ("T1595", "Active Scanning", "Keşif"),
                    ("T1040", "Network Sniffing", "Keşif"),
                    ("T1036", "Masquerading", "Savunma Atlatma"),
                ],
                "2B": [
                    ("T1566", "Phishing", "İlk Erişim"),
                    ("T1059", "Command and Scripting Interpreter", "Çalıştırma"),
                    ("T1204", "User Execution", "Çalıştırma"),
                ],
                "2C": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1505", "Server Software Component", "Kalıcılık"),
                ],
                "2D": [
                    ("T1566.001", "Spearphishing Attachment", "İlk Erişim"),
                    ("T1204.002", "Malicious File", "Çalıştırma"),
                ],
                "2E": [
                    ("T1525", "Implant Internal Image", "Kalıcılık"),
                    ("T1078", "Valid Accounts", "Savunma Atlatma"),
                ],
                # Seviye 3
                "3A": [
                    ("T1600", "Weaken Encryption", "Savunma Atlatma"),
                    ("T1557", "Adversary-in-the-Middle", "Kimlik Bilgisi Erişimi"),
                    ("T1040", "Network Sniffing", "Keşif"),
                ],
                "3B": [
                    ("T1486", "Data Encrypted for Impact", "Etki"),
                    ("T1490", "Inhibit System Recovery", "Etki"),
                    ("T1021", "Remote Services", "Yanal Hareket"),
                ],
                "3C": [
                    ("T1573", "Encrypted Channel", "Komuta Kontrol"),
                    ("T1557", "Adversary-in-the-Middle", "Kimlik Bilgisi Erişimi"),
                ],
                "3D": [
                    ("T1600", "Weaken Encryption", "Savunma Atlatma"),
                    ("T1587", "Develop Capabilities", "Kaynak Geliştirme"),
                ],
                "3E": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1647", "Smart Contract Exploitation", "Çalıştırma"),
                ],
                # Seviye 4
                "4A": [
                    ("T1498", "Network Denial of Service", "Etki"),
                    ("T1499", "Endpoint Denial of Service", "Etki"),
                    ("T1583", "Acquire Infrastructure", "Kaynak Geliştirme"),
                ],
                "4B": [
                    ("T1562", "Impair Defenses", "Savunma Atlatma"),
                    ("T1498", "Network Denial of Service", "Etki"),
                ],
                "4C": [
                    ("T1498.001", "Direct Network Flood", "Etki"),
                    ("T1498.002", "Reflection Amplification", "Etki"),
                ],
                "4D": [
                    ("T1098", "Account Manipulation", "Kalıcılık"),
                    ("T1078", "Valid Accounts", "Savunma Atlatma"),
                ],
                "4E": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1090", "Proxy", "Komuta Kontrol"),
                ],
                # Seviye 5
                "5A": [
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1594", "Search Victim-Owned Websites", "Keşif"),
                    ("T1589", "Gather Victim Identity Information", "Keşif"),
                ],
                "5B": [
                    ("T1059.001", "PowerShell", "Çalıştırma"),
                    ("T1021", "Remote Services", "Yanal Hareket"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                ],
                "5C": [
                    ("T1055", "Process Injection", "Savunma Atlatma"),
                    ("T1027", "Obfuscated Files or Information", "Savunma Atlatma"),
                    ("T1071", "Application Layer Protocol", "Komuta Kontrol"),
                ],
                "5D": [
                    ("T1068", "Exploitation for Privilege Escalation", "Yetki Yükseltme"),
                    ("T1134", "Access Token Manipulation", "Savunma Atlatma"),
                    ("T1543", "Create or Modify System Process", "Kalıcılık"),
                ],
                "5E": [
                    ("T1070", "Indicator Removal on Host", "Savunma Atlatma"),
                    ("T1562", "Impair Defenses", "Savunma Atlatma"),
                    ("T1555", "Credentials from Password Stores", "Kimlik Bilgisi Erişimi"),
                ],
                # Seviye 6
                "6A": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1059", "Command and Scripting Interpreter", "Çalıştırma"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                    ("T1021", "Remote Services", "Yanal Hareket"),
                    ("T1048", "Exfiltration Over Alternative Protocol", "Sızdırma"),
                ],
                "6B": [
                    ("T1059.001", "PowerShell", "Çalıştırma"),
                    ("T1098", "Account Manipulation", "Kalıcılık"),
                    ("T1557", "Adversary-in-the-Middle", "Kimlik Bilgisi Erişimi"),
                ],
                "6C": [
                    ("T1021.002", "SMB/Windows Admin Shares", "Yanal Hareket"),
                    ("T1550", "Use Alternate Authentication Material", "Savunma Atlatma"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                ],
                "6D": [
                    ("T1041", "Exfiltration Over C2 Channel", "Sızdırma"),
                    ("T1048", "Exfiltration Over Alternative Protocol", "Sızdırma"),
                    ("T1029", "Scheduled Transfer", "Sızdırma"),
                ],
                "6E": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1489", "Service Stop", "Etki"),
                ],
                # Seviye 7
                "7A": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                ],
                "7B": [
                    ("T1562", "Impair Defenses", "Savunma Atlatma"),
                    ("T1557", "Adversary-in-the-Middle", "Kimlik Bilgisi Erişimi"),
                ],
                "7C": [
                    ("T1189", "Drive-by Compromise", "İlk Erişim"),
                    ("T1059.007", "JavaScript", "Çalıştırma"),
                ],
                "7D": [
                    ("T1059", "Command and Scripting Interpreter", "Çalıştırma"),
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                ],
                "7E": [
                    ("T1558", "Steal or Forge Kerberos Tickets", "Kimlik Bilgisi Erişimi"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                ],
                # Seviye 8
                "8A": [
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1027", "Obfuscated Files or Information", "Savunma Atlatma"),
                ],
                "8B": [
                    ("T1055", "Process Injection", "Savunma Atlatma"),
                    ("T1071", "Application Layer Protocol", "Komuta Kontrol"),
                ],
                "8C": [
                    ("T1027", "Obfuscated Files or Information", "Savunma Atlatma"),
                    ("T1140", "Deobfuscate/Decode Files or Information", "Savunma Atlatma"),
                ],
                "8D": [
                    ("T1542", "Pre-OS Boot", "Kalıcılık"),
                    ("T1562", "Impair Defenses", "Savunma Atlatma"),
                ],
                "8E": [
                    ("T1547", "Boot or Logon Autostart Execution", "Kalıcılık"),
                    ("T1055", "Process Injection", "Savunma Atlatma"),
                ],
                # Seviye 9
                "9A": [
                    ("T1566", "Phishing", "İlk Erişim"),
                    ("T1204", "User Execution", "Çalıştırma"),
                ],
                "9B": [
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1589", "Gather Victim Identity Information", "Keşif"),
                ],
                "9C": [
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1078", "Valid Accounts", "Savunma Atlatma"),
                ],
                "9D": [
                    ("T1589", "Gather Victim Identity Information", "Keşif"),
                    ("T1598", "Phishing for Information", "Keşif"),
                ],
                "9E": [
                    ("T1589", "Gather Victim Identity Information", "Keşif"),
                    ("T1598", "Phishing for Information", "Keşif"),
                    ("T1078", "Valid Accounts", "Savunma Atlatma"),
                ],
                # Seviye 10
                "10A": [
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                    ("T1059", "Command and Scripting Interpreter", "Çalıştırma"),
                    ("T1003", "OS Credential Dumping", "Kimlik Bilgisi Erişimi"),
                    ("T1021", "Remote Services", "Yanal Hareket"),
                    ("T1048", "Exfiltration Over Alternative Protocol", "Sızdırma"),
                ],
                "10B": [
                    ("T1562", "Impair Defenses", "Savunma Atlatma"),
                    ("T1098", "Account Manipulation", "Kalıcılık"),
                ],
                "10C": [
                    ("T1592", "Gather Victim Host Information", "Keşif"),
                    ("T1078", "Valid Accounts", "Savunma Atlatma"),
                ],
                "10D": [
                    ("T1587", "Develop Capabilities", "Kaynak Geliştirme"),
                    ("T1588", "Obtain Capabilities", "Kaynak Geliştirme"),
                ],
                "10E": [
                    ("T1498", "Network Denial of Service", "Etki"),
                    ("T1499", "Endpoint Denial of Service", "Etki"),
                    ("T1190", "Exploit Public-Facing Application", "İlk Erişim"),
                ],
            }
            
            current_techniques = mitre_techniques.get(scenario_id, [("T1000", "Analiz Ediliyor", "Genel")])
            
            st.markdown("**Bu senaryoda kullanılan teknikler:**")
            
            # Faz takibine göre gruplandırma
            from collections import defaultdict
            phases = defaultdict(list)
            for tech_id, tech_name, phase in current_techniques:
                phases[phase].append((tech_id, tech_name))
            
            for phase, techs in phases.items():
                phase_icon = {
                    "Keşif": "🔍", "İlk Erişim": "🚪", "Çalıştırma": "⚡",
                    "Kalıcılık": "📌", "Yetki Yükseltme": "⬆️", "Savunma Atlatma": "🛡️",
                    "Kimlik Bilgisi Erişimi": "🔑", "Keşif": "🔍", "Yanal Hareket": "↔️",
                    "Komuta Kontrol": "📡", "Sızdırma": "📤", "Etki": "💥",
                    "Kaynak Geliştirme": "🔧"
                }.get(phase, "•")
                
                st.markdown(f"**{phase_icon} {phase}:**")
                for tech_id, tech_name in techs:
                    st.markdown(f'<span style="font-size:0.78rem;color:#d0d8e0;">  • <b>{tech_id}</b>: {tech_name}</span>', unsafe_allow_html=True)
            
            # ATT&CK matris linki
            st.caption(f"[MITRE ATT&CK Framework'te Görüntüle](https://attack.mitre.org/)")
        
        st.markdown("---")
        
        # ============================================
        # 5. HIZLI KOMUT REFERANSI (Dropdown)
        # ============================================
        with st.expander("⚡ HIZLI KOMUT REFERANSI", expanded=False):
            
            quick_refs = {
                "1A": {"komut": "`tara` → `gonder --port 80 --veri exploit`", "ipucu": "SSH portuna saldırma, engellenirsin!"},
                "1B": {"komut": "Kural ekle → AI Hamlesi Başlat", "ipucu": "En az 3 farklı kural ekle"},
                "1C": {"komut": "`detayli_tara A/B` → `exploit A/B`", "ipucu": "X-Real-Server: true olan gerçek sunucu"},
                "1D": {"komut": "DNS Sorgusu → İzole Et", "ipucu": "Uzun domain adları şüphelidir"},
                "1E": {"komut": "`dinle` → `cookie_cal`", "ipucu": "WEP ağlar daha kolay kırılır"},
                "2A": {"komut": "`normal_gezin` x2 → `gizli_tara` → `exploit`", "ipucu": "Önce normal davran, sonra tara"},
                "2B": {"komut": "Uyarı seç → Gerçek Tehdit / Yoksay", "ipucu": "Kritik uyarılara öncelik ver"},
                "2C": {"komut": "`test_basic` → `test_encoded` → `exploit`", "ipucu": "İkinci denemede atlatma şansı yüksek"},
                "2D": {"komut": "E-posta seç → Engelle / İzin Ver", "ipucu": "CEO ve BT'den gelen acil talepler şüpheli"},
                "2E": {"komut": "Bucket seç → Kapat → AI Tara", "ipucu": "Açık bucket kalmayana kadar devam et"},
                "3A": {"komut": "`yakala` x3 → `analiz_et` → `kirilma_dene`", "ipucu": "IPsec-AES128 en kolay kırılandır"},
                "3B": {"komut": "Sunucu İzole Et → Yedek Geri Yükle", "ipucu": "Önce izole et, sonra yedekten dön"},
                "3C": {"komut": "Anahtar Dağıt x3 → İmzalama Partisi", "ipucu": "%50 şifreli oranı yeterli"},
                "3D": {"komut": "`tara_eski` → `shor_atagi` → `exploit`", "ipucu": "Shor %80+ olunca başarılı"},
                "3E": {"komut": "`analiz_et` → `reentrancy_test` → `exploit`", "ipucu": "Oracle front-run yapabilir"},
                "4A": {"komut": "Vektör seç → Saldırı Başlat → Taktik Değiştir", "ipucu": "Yüksek yoğunluk + sık taktik değiştir"},
                "4B": {"komut": "Savunma seç → Uygula x5", "ipucu": "4 farklı katman yeterli"},
                "4C": {"komut": "Çözümleyici Tara x3 → ANY Başlat", "ipucu": "ANY sorgusu x8 amplifikasyon sağlar"},
                "4D": {"komut": "Sunucu Ekle → Cache → CDN", "ipucu": "Horizontal ölçeklendirme daha etkili"},
                "4E": {"komut": "PoP Ekle x3 → Cache Optimize", "ipucu": "En az 3 bölgede PoP bulundur"},
                "5A": {"komut": "Keşif seç → Keşif Yap x5", "ipucu": "Aynı tekniği tekrarlama, risk artar"},
                "5B": {"komut": "Olay seç → Tehdit / Yoksay", "ipucu": "PowerShell ve gece girişleri kritik"},
                "5C": {"komut": "Statik Analiz → Dinamik Analiz → Rapor", "ipucu": "3 IoC bulmadan rapor oluşturma"},
                "5D": {"komut": "SUID Binary → Servis → Token", "ipucu": "Başarısız deneme EDR riskini artırır"},
                "5E": {"komut": "Shell History → Event Log → Timestamp", "ipucu": "5'ten fazla temizlik tutarsızlık yaratır"},
                "6A": {"komut": "7 aşamayı sırayla tamamla", "ipucu": "Risk %40 altı agresif, %70+ pasif ol"},
                "6B": {"komut": "Müdahale seç → Uygula x5", "ipucu": "İzolasyon en güçlü ama 2. aşamada çalışır"},
                "6C": {"komut": "Pass-the-Hash → PsExec → WMI", "ipucu": "Her segmentte farklı teknik kullan"},
                "6D": {"komut": "HTTPS → Parçalı → Steganografi", "ipucu": "Steganografi en güvenli ama yavaş"},
                "6E": {"komut": "OT İzleme → PLC → Gateway", "ipucu": "OT güvenliğini %50+ tut"},
                "7A": {"komut": "UNION → Schema → Hash Çek → Kır", "ipucu": "Sırayla git, atlama yapma"},
                "7B": {"komut": "SQL → XSS → CSRF → Rate Limit", "ipucu": "En az 3 farklı kural türü"},
                "7C": {"komut": "Reflected → CSP Bypass → Cookie Stealer", "ipucu": "CSP'yi atlatmadan cookie çalamazsın"},
                "7D": {"komut": "Basit → Pipe → Blind → Reverse Shell", "ipucu": "4 keşif komutundan sonra shell dene"},
                "7E": {"komut": "Domain Keşfi → Kerberoasting → DCSync", "ipucu": "Kerberoasting olmadan DCSync çalışmaz"},
                "8A": {"komut": "Statik → 3x Breakpoint → Algoritma", "ipucu": "3 breakpoint şart"},
                "8B": {"komut": "PE → Sandbox → C2 → Rapor", "ipucu": "Sırayı bozma"},
                "8C": {"komut": "Entropi → OEP → Memory Dump → IAT", "ipucu": "OEP bulmadan dump alma"},
                "8D": {"komut": "Firmware Dump → Binary Diff → Temizle", "ipucu": "Dump almadan diff yapamazsın"},
                "8E": {"komut": "Syscall → Hidden Process → Kaldır", "ipucu": "Önce tespit et, sonra kaldır"},
                "9A": {"komut": "CEO → BT Güvenlik → Acil Şifre", "ipucu": "CEO ve BT en etkili şablonlar"},
                "9B": {"komut": "Phishing → Şifre → Sosyal Müh. → Simülasyon", "ipucu": "Tüm eğitimleri sırayla ver"},
                "9C": {"komut": "Tailgating → Pretexting → Otorite", "ipucu": "Risk %50'yi geçince taktik değiştir"},
                "9D": {"komut": "IT Destek → BT Güvenlik → CEO Asistanı", "ipucu": "IT Destek en inandırıcı senaryo"},
                "9E": {"komut": "Finans:Otorite → IT:Teknik → İK:Empatik", "ipucu": "Her departmana farklı yaklaşım"},
                "10A": {"komut": "7 aşama full-scope saldırı", "ipucu": "Bu final sınavın, her şeyi kullan"},
                "10B": {"komut": "5 farklı savunma katmanı", "ipucu": "Tüm savunmaları birleştir"},
                "10C": {"komut": "Tüm iyileştirmeleri uygula", "ipucu": "Olgunluğu %90+ yap"},
                "10D": {"komut": "Fuzzing → Crash → Root Cause → Exploit", "ipucu": "Sabırlı ol, en zor senaryo"},
                "10E": {"komut": "Tüm sektörleri %50+ tut", "ipucu": "Enerji ve Sağlık öncelikli"},
            }
            
            ref = quick_refs.get(scenario_id, {"komut": "Komutları terminalde gör", "ipucu": "Otopilotu izleyerek öğren"})
            st.markdown(f"**🎯 Strateji:** {ref['komut']}")
            st.markdown(f"**💡 İpucu:** {ref['ipucu']}")
        
        st.markdown("---")
        
        # ============================================
        # 6. OTOPİLOT KULLANIM KILAVUZU
        # ============================================
        st.markdown("### 🤖 OTOPİLOT KILAVUZU")
        
        if level_num <= 2:
            advice_icon = "🟢"
            advice_title = "Başlangıç"
            advice_text = "Önce otopilotu izle, sonra kendin tekrar et."
        elif level_num <= 4:
            advice_icon = "🟡"
            advice_title = "Gelişim"
            advice_text = "Önce kendin dene, takılırsan otopilotu aç."
        elif level_num <= 7:
            advice_icon = "🟠"
            advice_title = "İleri"
            advice_text = "Kendi stratejinle ilerle, sadece sıkışınca otopilotu kontrol et."
        else:
            advice_icon = "🔴"
            advice_title = "Uzman"
            advice_text = "Tamamen kendi başına yap. Otopilot sadece son çare."
        
        st.info(f"**{advice_icon} {advice_title}:** {advice_text}")
        
        steps = get_auto_pilot_steps(scenario_id)
        st.caption(f"📋 Bu senaryoda otopilot: **{len(steps)} adım**")
        
        with st.expander("🔍 Otopilot Adımlarını Gör", expanded=False):
            if steps:
                for i, (cmd, desc, delay) in enumerate(steps, 1):
                    st.caption(f"{i}. {desc}")
        
        st.markdown("---")
        
         # ============================================
        # 7. SENARYO BİLGİSİ
        # ============================================
        st.markdown("### 📋 SENARYO BİLGİSİ")
        
        scenario_num = int(scenario_id[0]) if scenario_id[0].isdigit() else 1
        scenario_sub = scenario_id[1] if len(scenario_id) > 1 else 'A'
        scenario_order = (scenario_num - 1) * 5 + (ord(scenario_sub) - ord('A') + 1)
        
        info = ALL_SCENARIOS.get(scenario_id, {})
        if info.get('type') == 'human_attack':
            rol_emoji = "🟢"
            rol_kisa = "Saldırgan"
        else:
            rol_emoji = "🔵"
            rol_kisa = "Savunmacı"
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Sıra", f"{scenario_order}/50")
        with col_b:
            st.metric("Seviye", f"{scenario_num}/10")
        
        st.markdown(f"**Rol:** {rol_emoji} {rol_kisa}")


# ============================================
# KARİYER YOL HARİTASI FONKSİYONU
# ============================================
def render_career_mapping():
    """Global istatistiklere göre kariyer yol haritası çıkarır"""
    
    gs = st.session_state.global_stats
    total_completed = len(gs['completed_scenarios'])
    
    if total_completed < 10:
        st.info("📊 Kariyer haritası için en az 10 senaryo tamamlamalısınız.")
        return
    
    st.markdown("---")
    st.markdown("### 🎯 KARİYER YOL HARİTASI")
    
    # Tamamlanan senaryolardan yetenek profili çıkar
    attack_score = 0
    defense_score = 0
    analysis_score = 0
    social_score = 0
    
    for s_id, score in gs['completed_scenarios'].items():
        num = int(s_id[0]) if s_id[0].isdigit() else 1
        info = ALL_SCENARIOS.get(s_id, {})
        
        if info.get('type') == 'human_attack':
            attack_score += score
        else:
            defense_score += score
        
        if num >= 5:
            analysis_score += score * 0.8
        if num >= 9:
            social_score += score * 0.7
    
    # Normalize
    max_possible = total_completed * 100
    attack_pct = min(100, (attack_score / max(1, max_possible * 0.5)) * 100)
    defense_pct = min(100, (defense_score / max(1, max_possible * 0.5)) * 100)
    analysis_pct = min(100, (analysis_score / max(1, max_possible * 0.3)) * 100)
    social_pct = min(100, (social_score / max(1, max_possible * 0.2)) * 100)
    
    # Kariyer rolleri ve gereksinimler
    career_roles = [
        {
            "name": "Penetration Tester (Kırmızı Takım)",
            "icon": "🔴",
            "requirements": {"Saldırı": 70, "Analiz": 50, "Savunma": 30, "Sosyal Mühendislik": 30},
            "salary": "$90,000 - $150,000",
            "certifications": ["OSCP", "GPEN", "CEH"]
        },
        {
            "name": "SOC Analisti (Mavi Takım)",
            "icon": "🔵",
            "requirements": {"Savunma": 70, "Analiz": 60, "Saldırı": 30, "Sosyal Mühendislik": 20},
            "salary": "$70,000 - $120,000",
            "certifications": ["Security+", "CySA+", "Blue Team Level 1"]
        },
        {
            "name": "Tehdit Avcısı (Threat Hunter)",
            "icon": "🟣",
            "requirements": {"Analiz": 80, "Savunma": 50, "Saldırı": 50, "Sosyal Mühendislik": 20},
            "salary": "$100,000 - $160,000",
            "certifications": ["GCFA", "GNFA", "MITRE ATT&CK Defender"]
        },
        {
            "name": "Kırmızı Takım Lideri",
            "icon": "🟠",
            "requirements": {"Saldırı": 85, "Analiz": 70, "Savunma": 50, "Sosyal Mühendislik": 60},
            "salary": "$130,000 - $200,000",
            "certifications": ["OSCP", "OSCE3", "CRTO"]
        },
        {
            "name": "Güvenlik Mimarı",
            "icon": "🟡",
            "requirements": {"Savunma": 80, "Analiz": 70, "Saldırı": 40, "Sosyal Mühendislik": 20},
            "salary": "$120,000 - $180,000",
            "certifications": ["CISSP", "CCSP", "SABSA"]
        },
    ]
    
    # En uygun rolü bul
    best_role = None
    best_score = 0
    
    for role in career_roles:
        score = 0
        score += min(role['requirements'].get('Saldırı', 0), attack_pct)
        score += min(role['requirements'].get('Savunma', 0), defense_pct)
        score += min(role['requirements'].get('Analiz', 0), analysis_pct)
        score += min(role['requirements'].get('Sosyal Mühendislik', 0), social_pct)
        
        if score > best_score:
            best_score = score
            best_role = role
    
    # Yetenek çubukları
    st.markdown("**📊 Yetenek Profilin:**")
    
    skills = [
        ("Saldırı", attack_pct, "#ff4444"),
        ("Savunma", defense_pct, "#4444ff"),
        ("Analiz", analysis_pct, "#ffaa00"),
        ("Sosyal Mühendislik", social_pct, "#aa44ff"),
    ]
    
    for skill_name, skill_pct, color in skills:
        st.markdown(f"**{skill_name}:** %{skill_pct:.0f}")
        st.progress(skill_pct / 100)
    
    # Önerilen rol
    if best_role:
        st.markdown("---")
        st.markdown(f"### {best_role['icon']} ÖNERİLEN ROL")
        st.markdown(f"**{best_role['name']}**")
        st.markdown(f"💰 Maaş Aralığı: {best_role['salary']}")
        st.markdown(f"📜 Önerilen Sertifikalar: {', '.join(best_role['certifications'])}")
        
        # Eksik yetenekler
        st.markdown("**📌 Geliştirilmesi Gerekenler:**")
        for skill_name, req_pct in best_role['requirements'].items():
            current = {"Saldırı": attack_pct, "Savunma": defense_pct, 
                      "Analiz": analysis_pct, "Sosyal Mühendislik": social_pct}.get(skill_name, 0)
            if current < req_pct:
                gap = req_pct - current
                st.markdown(f"• {skill_name}: %{gap:.0f} daha geliştirmelisiniz")


# ============================================
# SERTİFİKA FONKSİYONU
# ============================================
def check_certificate_eligibility():
    """Tüm seviyeler tamamlandı mı kontrol eder, sertifika butonu gösterir"""
    
    gs = st.session_state.global_stats
    total_completed = len(gs['completed_scenarios'])
    
    if total_completed >= 50:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🏅 SERTİFİKA")
        
        if st.sidebar.button("🎓 Sertifika Oluştur", use_container_width=True):
            # Sertifika verisi oluştur
            cert_data = {
                "name": "Siber Labirent Pro - Master",
                "level": "Level 10 - Expert",
                "completed_scenarios": total_completed,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "skills": {
                    "attack": sum(1 for s_id, s in gs['completed_scenarios'].items() 
                                 if ALL_SCENARIOS.get(s_id, {}).get('type') == 'human_attack'),
                    "defense": sum(1 for s_id, s in gs['completed_scenarios'].items() 
                                  if ALL_SCENARIOS.get(s_id, {}).get('type') == 'human_defend'),
                },
                "certificate_id": hashlib.sha256(
                    f"{datetime.now().timestamp()}".encode()
                ).hexdigest()[:16].upper()
            }
            
            st.sidebar.success(f"✅ Sertifika ID: {cert_data['certificate_id']}")
            st.sidebar.info("Bu ID ile sertifikanızı doğrulayabilirsiniz.")
            st.balloons()
    
    elif total_completed >= 25:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🏅 SERTİFİKA")
        st.sidebar.info(f"🔒 {50 - total_completed} senaryo daha tamamlayarak sertifika alabilirsiniz!")


# ============================================
# ANA UYGULAMA
# ============================================
def main():
    # ============================================
    # SIDEBAR - Tema (En Üst) + Seviye + Senaryo + İlerleme + Sertifika
    # ============================================
    
    # --- TEMA SEÇİMİ (En Üstte) ---
    st.sidebar.markdown("### 🎨 TEMA")
    themes = ["Matrix Yeşil", "Orman Yeşili", "Nane Yeşili", "Askeri Yeşil", "Zümrüt Yeşili","Okyanus", "Mor", "Alev", "Gece Yarısı", "Kömür Yeşili"]
    current_theme = st.session_state.get('selected_theme', 'Matrix')
    try:
        current_idx = themes.index(current_theme)
    except ValueError:
        current_idx = 0
    theme_choice = st.sidebar.selectbox(
        "Tema seçin:",
        themes,
        index=current_idx,
        key="theme_selector_sidebar",
        label_visibility="collapsed"
    )
    if theme_choice != current_theme:
        st.session_state.selected_theme = theme_choice
        st.rerun()
    
    st.sidebar.markdown("---")
    
   # --- BAŞLIK ---
    st.sidebar.markdown("""
    <div style='text-align:center;padding:8px 0;'>
        <h1 style='color:#00ff41;font-size:1.6rem;margin:0;line-height:1.2;'>🛡️ SİBER LABİRENT</h1>
        <p style='color:#5a9ed4;margin:4px 0;font-size:0.85rem;line-height:1.2;'>Siber Eğitim Simülasyonu</p>
        <p style='color:#888888;margin:4px 0;font-size:0.7rem;line-height:1.2;'>AHMET ALTINOK 2026</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # --- SEVİYE VE SENARYO SEÇİMİ ---
    levels = {
        "📗 Seviye 1: Veri Bahçesi": ["1A", "1B", "1C", "1D", "1E"],
        "📘 Seviye 2: Dijital Kale": ["2A", "2B", "2C", "2D", "2E"],
        "📙 Seviye 3: Solucan Deliği": ["3A", "3B", "3C", "3D", "3E"],
        "📕 Seviye 4: Fırtına": ["4A", "4B", "4C", "4D", "4E"],
        "📓 Seviye 5: Gölgeler İçinde": ["5A", "5B", "5C", "5D", "5E"],
        "📔 Seviye 6: Büyük Oyun": ["6A", "6B", "6C", "6D", "6E"],
        "📒 Seviye 7: Kod Enjeksiyonu": ["7A", "7B", "7C", "7D", "7E"],
        "📚 Seviye 8: Tersine Mühendislik": ["8A", "8B", "8C", "8D", "8E"],
        "📖 Seviye 9: Sosyal Mühendislik": ["9A", "9B", "9C", "9D", "9E"],
        "📜 Seviye 10: Nihai Sınav": ["10A", "10B", "10C", "10D", "10E"]
    }
    
    selected_level = st.sidebar.selectbox("📚 SEVİYE SEÇİN", list(levels.keys()))
    scenarios = levels[selected_level]
    
    scenario_labels = []
    for s_id in scenarios:
        info = ALL_SCENARIOS.get(s_id, {})
        title = info.get('title', s_id)
        if ':' in title:
            title = title.split(':', 1)[1].strip()
        role = ""
        if info.get('type') == 'human_attack':
            role = " [🟢 Saldırgan]"
        elif info.get('type') == 'human_defend':
            role = " [🔵 Savunmacı]"
        scenario_labels.append(f"{s_id}: {title}{role}")
    
    selected_label = st.sidebar.radio("🎯 SENARYO SEÇİN", scenario_labels)
    selected_scenario = selected_label.split(":")[0].strip()
    
    # --- İLERLEME ---
    level_num = int(selected_level.split(":")[0].split()[-1])
    st.sidebar.progress(level_num / 10)
    st.sidebar.caption(f"İlerleme: %{level_num * 10}")
    
    # --- SERTİFİKA KONTROLÜ ---
    check_certificate_eligibility()
    
    # --- KARİYER HARİTASI (Sidebar'da dropdown) ---
    with st.sidebar.expander("🎯 KARİYER HARİTASI", expanded=False):
        render_career_mapping()
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("<p style='text-align:center;color:#5a9ed4;font-size:0.75rem;'>🔐 Cyber Labyrinth Pro v4.0</p>", unsafe_allow_html=True)
    
    # ============================================
    # ANA İÇERİK + SAĞ PANEL (3:1 oranında)
    # ============================================
    col_main, col_panel = st.columns([3, 1])
    
    # ============================================
    # ANA İÇERİK (SOL TARAF)
    # ============================================
    with col_main:
        info = ALL_SCENARIOS.get(selected_scenario, {})
        if info:
            st.title(f"🎯 {info.get('title', selected_scenario)}")
            
            col_r1, col_r2 = st.columns(2)
            with col_r1:
                st.markdown(f"### 🟢 İnsan: **{info.get('role_human', 'N/A')}**")
            with col_r2:
                st.markdown(f"### 🤖 AI: **{info.get('role_ai', 'N/A')}**")
            
            with st.expander("📖 SENARYO DETAYLARI", expanded=True):
                st.markdown(f'<div class="scenario-desc">{info.get("desc", "")}</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            renderer = SCENARIO_RENDERERS.get(selected_scenario)
            if renderer:
                renderer()
            else:
                st.info(f"🛠️ {selected_scenario} senaryosu yükleniyor...")
        else:
            st.warning("Senaryo bilgisi bulunamadı. Lütfen geçerli bir senaryo seçin.")
    
    # ============================================
    # SAĞ PANEL - Sabit Kontrol Paneli
    # ============================================
    with col_panel:
        render_right_panel(selected_scenario, level_num)


# ============================================
# PROGRAM BAŞLANGICI
# ============================================
if __name__ == "__main__":
    main()