# İki Kaplumbağa Launch Dosyası (`launch_py`)

**Hazırlayan:** Furkan Ortatepe  
**Altyapı:** ROS 2 Humble / Python 3 (`rclpy`, `geometry_msgs`, `turtlesim`, `launch`, `launch_ros`)

Bu paket, tek bir ROS 2 launch dosyası (`iki_kaplumbaga.launch.py`) kullanarak `kt1` ve `kt2` isim alanları (namespace) altında iki ayrı `turtlesim_node` simülatörü başlatır ve her kaplumbağayı kendi `daire_param` düğümü ile farklı parametrelerde dairesel yörüngede hareket ettirir. Varsayılan parametreler `config/params.yaml` dosyasından okunur (**Bonus**) ve doğrusal hızlar komut satırından `hiz1` ve `hiz2` argümanlarıyla değiştirilebilir.

---

## Paket Yapısı

```text
launch_py/
├── config/
│   └── params.yaml                  # Bonus: kt1 ve kt2 için YAML parametre dosyası
├── launch/
│   └── iki_kaplumbaga.launch.py     # İki simülatör ve hareket düğümlerini başlatan launch dosyası
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py               # Parametreli dairesel hareket düğümü
├── resource/
│   └── launch_py
├── .gitignore
├── package.xml
├── setup.cfg
├── setup.py
├── rqt_graph.png                    # Düğüm ve topic bağlantı grafiği
├── turtlesim_ekran.png              # İki kaplumbağa simülasyon ekran görüntüsü
├── terminal_test.png                # Derleme ve çalıştırma terminal çıktısı
└── README.md
```

---

## Kurulum ve Çalıştırma Komutları

### 1. Paketi Çalışma Alanına İndirme ve Derleme

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/furkanortatepe/launch_py.git
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

### 2. Varsayılan Parametrelerle (YAML) Başlatma

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

### 3. Komut Satırından `hiz1` ve `hiz2` Argümanlarıyla Başlatma

Kaplumbağaların doğrusal hızlarını komut satırından vermek için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.6 hiz2:=0.9
```

Tanımlı launch argümanlarını görmek için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py --show-args
```

### 4. Düğüm, Topic ve Parametre Kontrol Komutları

Yeni bir terminalde çalışan düğümleri, konuları, parametreleri ve bağlantı grafiğini görüntülemek için:

```bash
source /opt/ros/humble/setup.bash
ros2 node list
ros2 topic list
ros2 param get /kt1/daire_param hiz
ros2 param get /kt2/daire_param hiz
rqt_graph
```

---

## Bonus: YAML Dosyasından Parametre Okuma (`config/params.yaml`)

Her iki namespace altındaki `daire_param` düğümü başlangıç parametrelerini `config/params.yaml` dosyasından alır:

```yaml
/kt1/daire_param:
  ros__parameters:
    hiz: 2.0
    acisal_hiz: 1.2

/kt2/daire_param:
  ros__parameters:
    hiz: 1.2
    acisal_hiz: -1.5
```

Komut satırından `hiz1` ve `hiz2` argümanları verildiğinde YAML dosyasındaki `hiz` değerinin üzerine yazılır; `acisal_hiz` değerleri ise YAML dosyasından okunmaya devam eder.

---

## Uygulama ve Test Ekran Görüntüleri

### Düğüm ve Topic Bağlantı Grafiği (`rqt_graph`)

`/kt1/daire_param` düğümü `/kt1/turtle1/cmd_vel` üzerinden `/kt1/turtlesim` simülatörünü, `/kt2/daire_param` düğümü ise `/kt2/turtle1/cmd_vel` üzerinden `/kt2/turtlesim` simülatörünü birbirinden bağımsız şekilde sürer:

![rqt_graph Ekran Görüntüsü](rqt_graph.png)

### İki Simülatör Çalışma Ekranı (`turtlesim_ekran.png`)

`kt1` ve `kt2` namespace'leri altında çalışan iki ayrı `turtlesim` penceresinde farklı hız ve yarıçaplarla çizilen daireler:

![İki Kaplumbağa Simülasyon Ekran Görüntüsü](turtlesim_ekran.png)

### Terminal Derleme ve Çalıştırma Çıktısı (`terminal_test.png`)

![Terminal Test Çıktısı](terminal_test.png)
