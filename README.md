Q-Learning ve Genetik Algoritma ile Ağ Yönlendirme Optimizasyonu

Bu proje, çok kriterli ağ yönlendirme (routing) problemini çözmek için
Q-Learning (Pekiştirmeli Öğrenme) ve Genetik Algoritma yaklaşımlarını kullanır.

Amaç; gecikme, bant genişliği kullanımı ve güvenilirlik gibi metrikleri dikkate alarak,
minimum bant genişliği gereksinimlerini kesin olarak sağlayan en uygun yolları bulmaktır.

Problem Tanımı
  Verilenler:
    Bir ağ grafiği (node ve edge’ler)
    
    Edge özellikleri:
      gecikme (delay)
      bant genişliği kapasitesi
      link güvenilirliği
      
    Node özellikleri:
      işlem gecikmesi
      node güvenilirliği

    Trafik talepleri (demand):
      kaynak (src)
      hedef (dst)
      minimum gerekli bant genişliği (demand_mbps)

Amaç:
  Minimum bant genişliği kısıtını (hard constraint) ihlal etmeden
  Toplam maliyeti minimize eden,
  Farklı trafik taleplerine uyum sağlayabilen,
  Etkin yönlendirme yolları bulmak.
  

Q-Learning (Pekiştirmeli Öğrenme)



  Bu projede Q-Learning, ağ yönlendirme probleminde en uygun geçiş politikasını öğrenmek amacıyla kullanılmıştır.
  
  Ağdaki her düğüm bir durum (state) olarak modellenmiştir.
  
  Bir düğümden komşu bir düğüme geçiş, bir aksiyon (action) olarak tanımlanmıştır.
  
  Q tablosu, yalnızca komşu düğümler arasındaki geçişlerin uzun vadeli değerlerini tutar.
  
  Q-Learning, deneme–yanılma yoluyla her düğümde hangi komşuya gitmenin uzun vadede daha avantajlı olduğunu öğrenir.
  Bu süreçte yalnızca anlık maliyetler değil, gelecekte elde edilecek ödüller de dikkate alınır.




Genetik Algoritma

  Genetik algoritma, kaynak ve hedef arasındaki aday yollar içinden en düşük maliyetli rotayı aramak için kullanılmıştır.

  Başlangıç popülasyonu, gecikmeye göre sıralanmış alternatif yollardan oluşturulur.

  Her birey bir yolu temsil eder. Uygunluk (fitness) değeri; gecikme, güvenilirlik ve kaynak kullanımının
  kullanıcı tarafından belirlenen ağırlıklarla toplanmasıyla hesaplanır. Minimum bant genişliğini sağlamayan yollar elenir.

  Seçilim, çaprazlama ve mutasyon işlemleriyle daha iyi yollar üretilir.

Arayüzde iki algoritmadan biri seçilir; QoS ağırlıkları (gecikme, güvenilirlik, kaynak) ve bant genişliği talebi
kullanıcı tarafından ayarlanır. Bulunan rota ağ grafiği üzerinde vurgulanır.


## Kurulum ve Çalıştırma

```bash
pip install -r requirements.txt
python main_gui.py                 # grafik arayüz
python qlearning_algo.py --test    # Q-learning senaryo testleri (sonuçlar CSV dosyasına yazılır)
```



## Proje Ekibi ve Kişisel Katkılarım

Bu çalışma, Bilgisayar Ağları dersi kapsamında akademik bir ekip projesi olarak geliştirilmiştir.

### Büşra Demirkıran'ın Katkıları

- Genetik Algoritma ve Q-Learning modüllerinin grafik kullanıcı arayüzüyle entegrasyonuna katkı sağladım.
- Kullanıcı arayüzünden alınan dinamik parametrelerin algoritmalara aktarılması üzerinde çalıştım.
- Q-Learning algoritmasının bellek yönetimi ve hedefe yönelik eğitim süreçlerinde performans iyileştirmeleri gerçekleştirdim.
- Farklı ağ senaryolarının otomatik olarak çalıştırılması ve sonuçların CSV formatında kaydedilmesi için test akışları geliştirdim.
- Haftalık proje takibi, teknik dokümantasyon, sunum ve final raporunun hazırlanmasına katkı sağladım.

## Proje Hakkında

Bu projede, ağ üzerindeki en uygun iletim rotasının belirlenmesi amacıyla Genetik Algoritma ve Q-Learning yöntemleri kullanılmıştır. Gecikme, güvenilirlik ve bant genişliği gibi ağ kriterleri değerlendirilmiş; algoritmalar grafik kullanıcı arayüzüyle bütünleştirilmiştir.


## Proje Raporu

Projenin yöntemlerini, sistem entegrasyonunu, test sürecini ve elde edilen sonuçları içeren nihai rapora aşağıdaki bağlantıdan ulaşabilirsiniz.

[Proje raporunu görüntüle](docs/ag-optimizasyonu-proje-raporu.pdf)

Proje raporunun hazırlanması, ekip çalışmalarının bütünleştirilmesi ve nihai düzenlemesi tarafımdan gerçekleştirilmiştir.
