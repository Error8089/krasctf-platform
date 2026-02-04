#!/usr/bin/env python3
"""
Лабораторная работа: Шифр Цезаря
Красноярский колледж отраслевых технологий и предпринимательства
Информационная безопасность
"""

import hashlib
import sys

def caesar_encrypt(text: str, shift: int) -> str:
    """Шифрование текста шифром Цезаря"""
    result = ""
    
    for char in text:
        if char.isalpha():
            # Русские буквы
            if 'а' <= char.lower() <= 'я':
                alphabet_size = 32
                base = ord('А') if char.isupper() else ord('а')
            else:
                # Английские буквы
                alphabet_size = 26
                base = ord('A') if char.isupper() else ord('a')
            
            shifted = (ord(char) - base + shift) % alphabet_size
            result += chr(base + shifted)
        else:
            result += char
    
    return result

def caesar_decrypt(text: str, shift: int) -> str:
    """Дешифрование шифром Цезаря"""
    return caesar_encrypt(text, -shift)

def brute_force_attack(ciphertext: str):
    """Атака перебором всех сдвигов"""
    print("\n" + "="*60)
    print("🔥 АТАКА BRUTE FORCE")
    print("="*60)
    
    results = []
    for shift in range(1, 33):
        decrypted = caesar_decrypt(ciphertext, shift)
        results.append((shift, decrypted))
        print(f"Сдвиг {shift:2d}: {decrypted}")
    
    return results

def check_flag(user_flag: str) -> bool:
    """Проверка правильности флага"""
    correct_flag = "KRAS_CTF{Цезарь_Уязвим_2024}"
    user_hash = hashlib.md5(user_flag.encode()).hexdigest()
    correct_hash = hashlib.md5(correct_flag.encode()).hexdigest()
    
    return user_hash == correct_hash, correct_hash

def main():
    """Главная функция лаборатории"""
    
    # Зашифрованный флаг для задания
    encrypted_flag = caesar_encrypt("KRAS_CTF{Цезарь_Уязвим_2024}", 7)
    
    print("="*70)
    print("🎓 ЛАБОРАТОРНАЯ РАБОТА №1: ШИФР ЦЕЗАРЯ")
    print("Колледж отраслевых технологий и предпринимательства, Красноярск")
    print("Дисциплина: Криптография")
    print("="*70)
    
    while True:
        print("\nМЕНЮ:")
        print("1. 📖 Теория шифра Цезаря")
        print("2. 🔐 Зашифровать текст")
        print("3. 🔓 Расшифровать текст")
        print("4. ⚔️  Brute force атака")
        print("5. 🎯 Практическое задание")
        print("6. 📊 Проверить флаг")
        print("7. 🚪 Выход")
        
        try:
            choice = input("\nВыберите пункт (1-7): ").strip()
            
            if choice == "1":
                print("""
📚 ТЕОРИЯ:
Шифр Цезаря — один из древнейших и простейших шифров.
Принцип: каждая буква алфавита сдвигается на фиксированное число позиций.

Пример (сдвиг 3):
А → Г, Б → Д, В → Е
A → D, B → E, C → F

Уязвимости:
1. Всего 33 возможных сдвига (русский алфавит)
2. Подвержен частотному анализу
3. Уязвим к brute force атаке
                """)
                
            elif choice == "2":
                text = input("Введите текст для шифрования: ")
                shift = int(input("Введите сдвиг (1-32): "))
                encrypted = caesar_encrypt(text, shift)
                print(f"✅ Зашифрованный текст: {encrypted}")
                
            elif choice == "3":
                text = input("Введите зашифрованный текст: ")
                shift = int(input("Введите сдвиг (1-32): "))
                decrypted = caesar_decrypt(text, shift)
                print(f"✅ Расшифрованный текст: {decrypted}")
                
            elif choice == "4":
                text = input("Введите зашифрованный текст для атаки: ")
                brute_force_attack(text)
                
            elif choice == "5":
                print("\n" + "="*60)
                print("🎯 ПРАКТИЧЕСКОЕ ЗАДАНИЕ")
                print("="*60)
                print(f"Зашифрованный флаг: {encrypted_flag}")
                print("\nЗадание:")
                print("1. Используйте brute force (пункт 4)")
                print("2. Найдите правильный сдвиг")
                print("3. Получите оригинальный флаг")
                print("4. Проверьте флаг (пункт 6)")
                print("\nПодсказка: сдвиг от 1 до 15")
                
            elif choice == "6":
                user_flag = input("Введите флаг (формат: KRAS_CTF{...}): ")
                is_correct, correct_hash = check_flag(user_flag)
                
                if is_correct:
                    print("\n" + "="*60)
                    print("✅ ПРАВИЛЬНО! Вы успешно взломали шифр Цезаря!")
                    print("="*60)
                    print(f"Флаг: {user_flag}")
                    print(f"MD5 хеш: {correct_hash}")
                    print("\n🎉 Молодец! Лабораторная работа выполнена.")
                else:
                    print("❌ Неверный флаг. Попробуйте еще раз.")
                    print("Для справки, MD5 хеш правильного флага:", correct_hash)
                    
            elif choice == "7":
                print("Выход из лаборатории...")
                sys.exit(0)
                
            else:
                print("❌ Неверный выбор. Введите число от 1 до 7.")
                
        except ValueError:
            print("❌ Ошибка: введите число!")
        except KeyboardInterrupt:
            print("\n\nВыход...")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    main()
