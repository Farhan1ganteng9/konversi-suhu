"""Konversi suhu antara Celsius, Fahrenheit, dan Kelvin."""


def celsius_ke_fahrenheit(c):
    return c * 9 / 5 + 32


def celsius_ke_kelvin(c):
    return c + 273.15


def fahrenheit_ke_celsius(f):
    return (f - 32) * 5 / 9


def kelvin_ke_celsius(k):
    return k - 273.15


def tampilkan(celsius):
    print(f"{celsius:.2f} °C = {celsius_ke_fahrenheit(celsius):.2f} °F "
          f"= {celsius_ke_kelvin(celsius):.2f} K")


def main():
    print("=== Konversi Suhu ===")
    print("1. Dari Celsius  2. Dari Fahrenheit  3. Dari Kelvin")
    pilihan = input("Pilih satuan asal (1-3): ").strip()
    try:
        nilai = float(input("Masukkan nilai suhu: "))
    except ValueError:
        print("Nilai suhu harus berupa angka.")
        return
    if pilihan == "1":
        tampilkan(nilai)
    elif pilihan == "2":
        tampilkan(fahrenheit_ke_celsius(nilai))
    elif pilihan == "3":
        tampilkan(kelvin_ke_celsius(nilai))
    else:
        print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
