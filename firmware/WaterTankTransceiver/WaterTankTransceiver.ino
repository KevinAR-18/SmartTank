#include <SoftwareSerial.h>
#include <OneWire.h>
#include <DallasTemperature.h>

// TDS
#define TdsSensorPin A1
#define VREF 5.0
#define SCOUNT 30

int analogBuffer[SCOUNT];  // store the analog value in the array, read from ADC
int analogBufferTemp[SCOUNT];
int analogBufferIndex = 0, copyIndex = 0;
float averageVoltage = 0, tdsValue = 0, temperature = 25;

// DS18B20
const int oneWireBusPin = 4;
OneWire oneWire(oneWireBusPin);
DallasTemperature sensorDS(&oneWire);

// AJ-SR04M
const int trigPin = 2;
const int echoPin = 3;
const int tankHeight = 100;

// pH
float calibration_value = 24.4 - 0.195;  // 21.34
int buffer_arr[10], temp;
unsigned long avgval;
#define PH_PIN A0

// GPS
#include <TinyGPS++.h>
// Pin untuk komunikasi serial dengan modul GPS
int RXPin = 12; // Terhubung ke TX GPS
int TXPin = 13; // Terhubung ke RX GPS
int GPSBaud = 9600; // Baud rate modul GPS

// Membuat objek TinyGPS++ dan SoftwareSerial
TinyGPSPlus gps;
SoftwareSerial gpsSerial(RXPin, TXPin);
float latitude = 0.0;
float longitude = 0.0;

// Komunikasi GSM
SoftwareSerial sim800(14, 15);  // RX, TX untuk komunikasi serial dengan SIM800L
String nomorHP = "+62XXXXXXXXXXX"; // Ganti dengan nomor SIM Desk Transceiver (penerima balasan data)

float celsius, waterLevel, pH, tds;

String allSensor;

void setup() {
  
  // put your setup code here, to run once:
  Serial.begin(19200);

  // DS18B20
  sensorDS.begin();

  // GPS
  gpsSerial.begin(GPSBaud);
  Serial.println("Menunggu data GPS...");

  // TDS
  pinMode(TdsSensorPin, INPUT);

  // AJ-SR04M
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);

  // LED Indicator
  pinMode(20, OUTPUT);  // Mengatur pin 20 sebagai output (LED)

  // GSM 800L
  sim800.begin(19200);  // Serial komunikasi dengan SIM800L
  delay(1000);

  // Cek koneksi SIM800L
  Serial.println("Initializing SIM800L...");

  // Kirim perintah AT untuk memastikan koneksi ke SIM800L
  sim800.println("AT");
  delay(1000);
  if (sim800.available()) {
    Serial.println(sim800.readString());  // Mencetak balasan dari SIM800L
  }

  // Mengatur mode teks untuk SMS
  sim800.println("AT+CMGF=1");
  delay(1000);
  if (sim800.available()) {
    Serial.println("Setting text mode:");
    Serial.println(sim800.readString());
  }

  // Menyetel mode untuk menampilkan SMS yang diterima secara langsung
  sim800.println("AT+CNMI=1,2,0,0,0");
  delay(1000);
  if (sim800.available()) {
    Serial.println("Setting new message indication:");
    Serial.println(sim800.readString());
  }

  Serial.println("SIM800L Initialized and Ready.");

  digitalWrite(20, HIGH);
  delay(3000);
  digitalWrite(20, LOW);
}

void loop() {
  // put your main code here, to run repeatedly:
  // Read DS18B20 Sensor
  sensorDS.requestTemperatures();
  celsius = sensorDS.getTempCByIndex(0);
  Serial.print("Suhu: ");
  Serial.print(celsius);
  delay(100);

  readTDS();
  // delay(100);
  tds = calculateTDS();
  // tds = random(149, 154);
  Serial.print("| TDS: ");
  Serial.print(tds);
  delay(100);
  
  waterLevel = measureWaterLevel();
  Serial.print("| Water Level: ");
  Serial.print(waterLevel);
  delay(100);

  pH = readPH();
  // pH = (random(698, 711) / 100.0);
  Serial.print("| pH: ");
  Serial.print(pH);
  delay(100);

  readGPS();

  allSensor = String(latitude, 6) + "," + String(longitude, 6) + "," + String(pH, 2) + "," + String(tds, 0) + "," + String(celsius, 2) + "," + String(waterLevel, 2);

  Serial.print("| All Sensor: ");
  Serial.println(allSensor);

  // Validasi jika ada error pada sensor
  if (isnan(celsius) || isnan(tds) || isnan(waterLevel) || isnan(pH)) {
    Serial.println("Error: Sensor readings invalid!");
    return;
  }

  // Menerima SMS
  if (sim800.available()) {
    String sms = sim800.readString();  // Membaca seluruh string SMS

    // Periksa apakah SMS mengandung "ON" atau "OFF" untuk mengontrol LED
    if (sms.indexOf("ON") >= 0) {
      // delay(1000);
      kirimSMS(nomorHP, allSensor);
      // delay(1000);
      Serial.println("Turning on LED");

      // Berkedip 6  kali dengan LED
      for (int i = 0; i < 6; i++) {
        digitalWrite(20, HIGH);  // Nyalakan LED
        delay(500);
        digitalWrite(20, LOW);  // Matikan LED
        delay(500);
      }

    } else if (sms.indexOf("OFF") >= 0) {
      Serial.println("Turning off LED");
      digitalWrite(20, LOW);  // Matikan LED
    }
  }
}

// TDS
void readTDS() {
  analogBuffer[analogBufferIndex] = analogRead(TdsSensorPin);  // read the analog value and store into the buffer
  analogBufferIndex++;
  if (analogBufferIndex == SCOUNT)
    analogBufferIndex = 0;
}

// TDS
float calculateTDS() {
  for (copyIndex = 0; copyIndex < SCOUNT; copyIndex++)
    analogBufferTemp[copyIndex] = analogBuffer[copyIndex];

  averageVoltage = getMedianNum(analogBufferTemp, SCOUNT) * (float)VREF / 1024.0;  // Convert to voltage value
  float compensationCoefficient = 1.0 + 0.02 * (temperature - 25.0);               // Temperature compensation formula
  float compensationVoltage = averageVoltage / compensationCoefficient;            // Temperature compensation
  tdsValue = (133.42 * compensationVoltage * compensationVoltage * compensationVoltage
              - 255.86 * compensationVoltage * compensationVoltage
              + 857.39 * compensationVoltage)
             * 0.5;  // Convert voltage value to TDS value

  return tdsValue;
}

// TDS
int getMedianNum(int bArray[], int iFilterLen) {
  int bTab[iFilterLen];
  for (byte i = 0; i < iFilterLen; i++)
    bTab[i] = bArray[i];

  int i, j, bTemp;
  for (j = 0; j < iFilterLen - 1; j++) {
    for (i = 0; i < iFilterLen - j - 1; i++) {
      if (bTab[i] > bTab[i + 1]) {
        bTemp = bTab[i];
        bTab[i] = bTab[i + 1];
        bTab[i + 1] = bTemp;
      }
    }
  }
  if ((iFilterLen & 1) > 0)
    bTemp = bTab[(iFilterLen - 1) / 2];
  else
    bTemp = (bTab[iFilterLen / 2] + bTab[iFilterLen / 2 - 1]) / 2;

  return bTemp;
}

// AJ-SR04M
float measureWaterLevel() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH);
  float distance = duration * 0.034 / 2;
  float waterLevel = tankHeight - distance;

  if (waterLevel < 0) {
    waterLevel = 0;
  }

  return waterLevel;
}

// pH
float readPH() {
  for (int i = 0; i < 10; i++) {
    buffer_arr[i] = analogRead(PH_PIN);
    delay(30);
  }

  for (int i = 0; i < 9; i++) {
    for (int j = i + 1; j < 10; j++) {
      if (buffer_arr[i] > buffer_arr[j]) {
        temp = buffer_arr[i];
        buffer_arr[i] = buffer_arr[j];
        buffer_arr[j] = temp;
      }
    }
  }

  avgval = 0;
  for (int i = 2; i < 8; i++)
    avgval += buffer_arr[i];

  float volt = (float)avgval * 5.0 / 1024 / 6;
  float ph_act = -5.70 * volt + calibration_value;

  return ph_act;
}

// GSM 800L
void kirimSMS(String noHP, String pesan) {
  sim800.println("AT+CMGF=1");  // Mengatur mode teks
  delay(1000);
  sim800.print("AT+CMGS=\"");
  sim800.print(noHP);  // Memasukkan nomor tujuan
  sim800.println("\"");
  delay(1000);
  sim800.print(pesan);  // Mengirim pesan SMS
  delay(1000);
  sim800.write(26);  // Karakter CTRL+Z untuk mengirim SMS
  delay(1000);
  Serial.println("SMS Sent!");  // Debug: Menampilkan pesan bahwa SMS telah terkirim
}

void readGPS() {
  while (gpsSerial.available() > 0) {
    char c = gpsSerial.read();
    gps.encode(c);

    // Jika data lokasi baru tersedia, simpan ke variabel global
    if (gps.location.isUpdated()) {
      latitude = gps.location.lat();
      longitude = gps.location.lng();

      // Tampilkan data di Serial Monitor
      Serial.print("Latitude: ");
      Serial.println(latitude, 6);
      Serial.print("Longitude: ");
      Serial.println(longitude, 6);
      Serial.println();
      return; // Keluar dari fungsi setelah data diperbarui
    }
  }

  // Jika data lokasi tidak valid
  if (!gps.location.isValid()) {
    latitude = 0.0;   // Koordinat cadangan, ganti dengan lokasi tangki
    longitude = 0.0;
  }
}