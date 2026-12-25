#include <SoftwareSerial.h>

SoftwareSerial sim800(3, 4);  // RX, TX untuk komunikasi serial dengan SIM800L
String nomorHP;

void setup() {
  Serial.begin(19200);  // Serial monitor untuk debugging
  sim800.begin(19200);  // Serial komunikasi dengan SIM800L
  pinMode(20, OUTPUT);  // Menyetel pin 20 sebagai output (LED)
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

  digitalWrite(20, HIGH);  // Nyalakan LED
  delay(3000);
  digitalWrite(20, LOW);   // Matikan LED
}

void loop() {
  // Menerima nomor HP dari Python dan membuat LED berkedip 3 kali
  if (Serial.available()) {
    nomorHP = Serial.readString();
    nomorHP.trim(); // Menghapus spasi di awal dan akhir string
    Serial.println("Nomor HP diterima: " + nomorHP);  // Debug: Menampilkan nomor HP

    // Berkedip 3 kali dengan LED
    for (int i = 0; i < 3; i++) {
      digitalWrite(20, HIGH);  // Nyalakan LED
      delay(500);
      digitalWrite(20, LOW);   // Matikan LED
      delay(500);
    }
  
    kirimSMS(nomorHP, "ON");
  }


  // Menerima SMS
  if (sim800.available()) {
    String sms = sim800.readString();  // Membaca seluruh string SMS
    sms.replace("\r", ""); // Menghapus karakter carriage return yang tidak diinginkan
    sms.replace("\n", ""); // Menghapus karakter newline yang tidak diinginkan

    Serial.println("Raw SMS: " + sms);  // Debug: Menampilkan SMS sebelum diproses

    // Menggabungkan dua baris menjadi satu (misalnya jika ada newline)
    sms.replace("\n", " ");  // Mengganti newline dengan spasi

    Serial.println("Processed SMS: " + sms);  // Debug: Menampilkan SMS setelah penggabungan

    // Menemukan data setelah timestamp "24/11/18,14:15:24+28"
    int startIndex = sms.indexOf("+28\"") + 4; // Posisi setelah "+28\""
    if (startIndex != -1 && startIndex < sms.length()) {
      String data = sms.substring(startIndex); // Mengambil substring dari startIndex hingga akhir
      data.trim(); // Menghapus spasi di awal dan akhir string
      Serial.println("[DATA]:" + data); // Menandai dan mengirim data penting ke Python
    } else {
      Serial.println("No valid data found after the timestamp."); // Debug
    }

    for (int i = 0; i < 3; i++) {
      digitalWrite(20, HIGH);  // Nyalakan LED
      delay(500);
      digitalWrite(20, LOW);   // Matikan LED
      delay(500);
    }
  }
}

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