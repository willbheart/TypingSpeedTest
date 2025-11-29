#!/usr/bin/env python3
"""
Главный файл приложения для тестирования скорости печати
"""

from views.main_window import TypingSpeedApp

def main():
    """Запуск приложения"""
    app = TypingSpeedApp()
    app.run()

if __name__ == "__main__":
    main()