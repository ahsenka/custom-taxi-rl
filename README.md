#  6x6 Custom Taxi Environment ve Q-Learning Uygulaması

Bu proje, Gymnasium kütüphanesindeki klasik **Taxi-vx** ortamının genişletilerek yeniden tasarlanmasını ve bu ortam üzerinde **Q-learning algoritması** ile ajan eğitilmesini içermektedir.

---

##  Projenin Amacı

Bu çalışmanın amacı:

- Klasik Taxi problem mantığını anlamak
- Ortamı özelleştirerek daha karmaşık hale getirmek
- Reinforcement Learning (Pekiştirmeli Öğrenme) algoritmalarını uygulamak
- Eğitilmiş bir ajan ile problemi çözmek

---

##  Yapılan Geliştirmeler

Orijinal Taxi-vx ortamı aşağıdaki şekilde genişletilmiştir:

| Özellik              | Orijinal Taxi-vx | Bu Proje |
|---------------------|------------------|----------|
| Grid Boyutu         | 5x5              | **6x6**  |
| Lokasyon Sayısı     | 4                | **5**    |
| Toplam State Sayısı | 500              | **1080** |

---

## State (Durum) Yapısı

Her durum aşağıdaki 4 bileşenden oluşur:

- Taxi'nin satır konumu (0–5)
- Taxi'nin sütun konumu (0–5)
- Yolcunun konumu:
  - 5 farklı lokasyon
  - veya taksinin içinde (1 ek durum)
- Hedef lokasyon (5 seçenek)

Toplam durum sayısı: 6 × 6 × 6 × 5 = 1080


Bu yapı, encode/decode fonksiyonları ile tek bir sayıya dönüştürülmektedir.

---

##  Aksiyonlar (Action Space)

Ajanın gerçekleştirebildiği aksiyonlar:

| Kod | Aksiyon |
|-----|--------|
| 0   | Aşağı (South) |
| 1   | Yukarı (North) |
| 2   | Sağa (East) |
| 3   | Sola (West) |
| 4   | Yolcu al (Pickup) |
| 5   | Yolcu bırak (Dropoff) |

---

##  Ödül Sistemi (Reward Function)

| Durum                          | Ödül |
|--------------------------------|------|
| Normal hareket                 | -1   |
| Yanlış pickup / dropoff        | -10  |
| Doğru hedefe teslim            | +20  |

---

## Ortam Tasarımı

Ortam, Gymnasium standardına uygun şekilde aşağıdaki metodlar ile geliştirilmiştir:

- `reset()` → başlangıç durumu üretir
- `step(action)` → aksiyona göre yeni state üretir
- `render()` → ortamı terminalde görselleştirir

Özel lokasyonlar:

R: (0,0)
G: (0,5)
Y: (5,0)
B: (5,5)
W: (2,2)


---

##  Kullanılan Algoritma: Q-Learning

Bu projede model-free bir reinforcement learning algoritması olan **Q-learning** kullanılmıştır.

Güncelleme denklemi: Q(s,a) = Q(s,a) + α [r + γ max Q(s',a') − Q(s,a)]


### Kullanılan Parametreler

| Parametre        | Değer |
|------------------|------|
| Learning Rate    | 0.1  |
| Discount Factor  | 0.99 |
| Epsilon başlangıç| 1.0  |
| Epsilon decay    | 0.999 |
| Episode sayısı   | 10000 |

---

##  Eğitim Sonuçları

Ajan eğitim sürecinde zamanla daha iyi performans göstermiştir.

📈 Eğitim grafiği:

![Training](training_rewards.png)

---

##  Test (Evaluation) Sonuçları

Eğitim tamamlandıktan sonra ajan test edilmiştir.

| Metrik           | Değer |
|------------------|------|
| Test Episode     | 200  |
| Başarı Oranı     | **%99** |
| Ortalama Ödül    | **6.12** |
| Ortalama Adım    | **14.67** |

📊 Başarı oranı grafiği:

![Evaluation](evaluation_success_rate.png)



---

##  Demo (Ajan Davranışı)

Eğitilmiş ajan bir bölümde:

- Yolcuyu doğru şekilde bulur
- Pickup işlemini gerçekleştirir
- En kısa yoldan hedefe gider
- Dropoff işlemini yapar

## Demo Çıktısı (Örnek Episode)

Aşağıda eğitilmiş ajanın bir bölümde sergilediği davranışın örnek bir kesiti verilmiştir:

```text
=== DEMO START ===
========================================
Taxi position    : (2, 4)
Passenger state  : 4
Destination      : 2 (Y)
========================================
     R      .      .      .      .      G
     .      .      .      .      .      .
     .      .   P(W)      .      T      .
     .      .      .      .      .      .
     .      .      .      .      .      .
  D(Y)      .      .      .      .      B
========================================

STEP 1
Action : 3 (west)
Reward : -1
========================================
Taxi position    : (2, 3)
Passenger state  : 4
Destination      : 2 (Y)
========================================
     R      .      .      .      .      G
     .      .      .      .      .      .
     .      .   P(W)      T      .      .
     .      .      .      .      .      .
     .      .      .      .      .      .
  D(Y)      .      .      .      .      B
========================================

STEP 2
Action : 3 (west)
Reward : -1
========================================
Taxi position    : (2, 2)
Passenger state  : 4
Destination      : 2 (Y)
========================================
     R      .      .      .      .      G
     .      .      .      .      .      .
     .      .      T      .      .      .
     .      .      .      .      .      .
     .      .      .      .      .      .
  D(Y)      .      .      .      .      B
========================================

... (Devamı için demo_output.txt dosyasına bakınız) ...

STEP 9
Action : 5 (dropoff)
Reward : 20
========================================
Taxi position    : (5, 0)
Passenger state  : 2
Destination      : 2 (Y)
========================================
     R      .      .      .      .      G
     .      .      .      .      .      .
     .      .      W      .      .      .
     .      .      .      .      .      .
     .      .      .      .      .      .
     T      .      .      .      .      B
========================================

=== DEMO FINISHED ===
Terminated: True
Truncated : False
##  Proje Yapısı

taxi-homework/
│
├── .venv/
├── custom_taxi/
│   ├── __init__.py
│   └── env.py
│
├── test_taxi.py
├── decode_taxi_state.py
├── custom_state_test.py
├── test_custom_env.py
├── test_step_env.py
├── test_render_env.py
├── test_manual_success.py
├── train_q_learning.py
├── evaluate_agent.py
├── demo_agent.py
├── demo_output.txt
├── q_table.npy
├── training_rewards.png
├── evaluation_success_rate.png
├── evaluation_summary.txt
└── README.md


---

Nasıl Çalıştırılır?

pip install gymnasium numpy matplotlib
python train_q_learning.py
python evaluate_agent.py
python demo_agent.py
