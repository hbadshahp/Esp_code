# config.py

# =============================
# BOARD INFORMATION
# Put all configuration here
# =============================

CLIENT_ID = "215"

# =============================
# WIFI SETTINGS
# =============================

WIFI_SSID = "RaspberryPi-Hotspot"
WIFI_PASSWORD = "iota2026"

#WIFI_SSID  = "raspi4-iiot"
#WIFI_PASSWORD = "iota2024"

#WIFI_SSID  = "wifi2-iiot"
#WIFI_PASSWORD = "iota2024"

# =============================
# MQTT SETTINGS
# =============================

MQTT_SERVER = "10.42.0.1"
MQTT_PORT = 1883

MQTT_USER = "npdtom"
MQTT_PASSWORD = "npd@tom"

MQTT_SUBSCRIBE_TOPIC = "die_signal215"

TOPIC_UHF = b"UHFRFID"
TOPIC_COUNT = b"COUNT52"
TOPIC_DIE_HEIGHT = b"J2"

TOPIC_RELAY_STATUS = "relay_status_215"
TOPIC_RELAY_ERROR = "relay_error_215"

# =============================
# HARDWARE PINS
# =============================

RELAY_PIN = 6
SENSOR_PIN = 7

# =============================
# SAFETY SETTINGS
# =============================

MAX_RELAY_ON_DURATION = 300000   # 5 minutes
STATUS_PUBLISH_INTERVAL = 5000