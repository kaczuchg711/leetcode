import serial
import time


def scan_baudrate(port_name):
    """
    Próbuje znaleźć właściwą prędkość (baud rate) dla danego portu szeregowego.
    """
    # Lista najczęstszych prędkości w routerach (Cisco używa często 9600, nowsze 115200)
    baud_rates = [
        1200,
        2400,
        4800,
        9600,
        19200,
        38400,
        57600,
        115200,
        460800,
        921600,
        230400]
    print(f"--- Rozpoczynam skanowanie portu: {port_name} ---")
    result = []
    for baud in baud_rates:
        print(f"Testuję prędkość: {baud}...", end=" ")

        try:
            # 1. Otwieramy port z daną prędkością
            # timeout=2 oznacza, że czekamy max 2 sekundy na odpowiedź
            ser = serial.Serial(port_name, baud, timeout=2)

            # 2. Wysyłamy sygnał "Enter" (\r\n), aby obudzić konsolę
            ser.write(b'\r\n')
            time.sleep(1)  # Czekamy chwilę na przetworzenie przez router

            # 3. Sprawdzamy, czy przyszła odpowiedź
            if ser.in_waiting > 0:
                # Odczytujemy bajty
                response_bytes = ser.read(ser.in_waiting)

                # Próbujemy odkodować bajty na tekst
                # errors='ignore' pomija znaki, których nie da się odczytać (szum)
                response_text = response_bytes.decode('utf-8', errors='ignore')

                # 4. Prosta logika: jeśli w odpowiedzi są litery lub cyfry, to sukces.
                # Błędna prędkość zazwyczaj zwraca dziwne znaki specjalne.
                if any(c.isalnum() for c in response_text):
                    print(f"\n-> SUKCES!")
                    print(f"-> SUKCES!")
                    print(f"-> SUKCES!")
                    print(f"\n\t[!] Znaleziono poprawną prędkość: {baud}\n")
                    print(f"-> SUKCES!")
                    print(f"-> SUKCES!")
                    print(f"-> SUKCES!")
                    print(f"Otrzymana odpowiedź z routera:\n{response_text.strip()}")

                    ser.close()
                    result.append(baud)
                else:
                    print("-> Odebrano śmieci (nieczytelne dane).")
            else:
                print("-> Brak odpowiedz (timeout).")

            ser.close()

        except serial.SerialException as e:
            print(f"\nBłąd otwarcia portu: {e}")
            break  # Jeśli nie można otworzyć portu w ogóle, przerywamy pętlę

    print("\n--- Koniec skanowania ---")
    return result


# --- Konfiguracja i Uruchomienie ---

# WAŻNE: Tu wpisz nazwę swojego portu:
# Windows: zazwyczaj 'COM1', 'COM3', itd. (sprawdź w Menedżerze Urządzeń)
# Linux/Mac: zazwyczaj '/dev/ttyUSB0' lub '/dev/tty.usbserial...'
moj_port = 'COM6'

scan_baudrate(moj_port)
