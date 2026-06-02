import random
import vk_api

# ВАШИ ДАННЫЕ УЖЕ ВСТАВЛЕНЫ СЮДА
TOKEN = "vk1.a.n9sQGT2e9jEweaCBpPn0cYmnZGCiW1AQ41Hqj8pD6NcertPi68dv-Hh5kwzyirPvThLpKCrXO2pe6e6Mmj2GTWO7IUbk7pxfspTy4fk_8oQ3Svu4BOiBKuePSDgPmhpqkbcOYYvqgHkvP428HwGxRfobDJWwKX6JxEDYKpscqCziaH2v7sciaXG6P7rmphGvunq5lgLuNljm3XhIG9lnxg"
USER_ID = 739018156

# Текст, который отправится автоматически в ВК
MESSAGE_TEXT = (
    "Появилась проблема с ноутом (опять).\n\n"
    "Данные входа ассистент (если забыл):\n"
    "Логин: 204 142 722\n"
    "Пароль: e757Bs"
)

def main():
    try:
        print("Отправка сообщения в ВК...")
        
        # Авторизация в ВК
        vk_session = vk_api.VkApi(token=TOKEN)
        vk = vk_session.get_api()
        
        # Отправка сообщения
        vk.messages.send(
            user_id=USER_ID,
            message=MESSAGE_TEXT,
            random_id=random.getrandbits(64)
        )
        
        # Вывод успешного сообщения и вашей инструкции
        print("\n[+] Успешно отправлено!")
        print("Ожидайте подключение к ноутбуку либо свяжитесь в MAX через написанный номер внизу документа \"ПРОЧИТАТЬ ОБЯЗАТЕЛЬНО\"")
        
    except Exception:
        # Ваша надпись на случай любой ошибки (нет интернета, пользователь заблокировал бота и т.д.)
        print("\n[-] К сожалению, отправить сигнал о проблеме не вышло, попробуйте написать в MAX по номеру внизу документа \"ПРОЧИТАТЬ ОБЯЗАТЕЛЬНО\".")
        
    # Задержка окна до нажатия Enter
    print("\n" + "="*50)
    input("Нажмите ENTER для выхода из программы...")

if __name__ == "__main__":
    main()