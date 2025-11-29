"""
Главное окно приложения
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time

from models.typing_test import TypingTest
from models.high_scores import HighScoreManager
from utils.constants import TEXT_SAMPLES, COLOR_SCHEME
from views.widgets import StatsFrame, TextDisplay, InputArea, ControlButtons, HighScoresTable


class TypingSpeedApp:
    """Главный класс приложения"""

    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()

        # Инициализация моделей
        self.typing_test = TypingTest(TEXT_SAMPLES)
        self.score_manager = HighScoreManager()

        # Создание интерфейса
        self.create_widgets()
        self.setup_bindings()

    def setup_window(self):
        """Настройка главного окна"""
        self.root.title("Тест скорости печати")
        self.root.geometry("900x700")
        self.root.configure(bg=COLOR_SCHEME['background'])
        self.root.minsize(800, 600)

    def create_widgets(self):
        """Создание всех элементов интерфейса"""
        # Заголовок
        self.create_title_frame()

        # Статистика
        self.stats_frame = StatsFrame(self.root)
        self.stats_frame.pack(fill=tk.X, padx=20, pady=10)

        # Область с примером текста
        self.text_display = TextDisplay(self.root)
        self.text_display.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Область для ввода
        self.input_area = InputArea(self.root)
        self.input_area.pack(fill=tk.X, padx=20, pady=10)

        # Кнопки управления
        self.control_buttons = ControlButtons(self.root)
        self.control_buttons.pack(fill=tk.X, padx=20, pady=10)
        self.control_buttons.set_start_callback(self.start_test)
        self.control_buttons.set_reset_callback(self.reset_test)
        self.control_buttons.set_new_text_callback(self.new_text)

        # Таблица рекордов
        self.scores_table = HighScoresTable(self.root)
        self.scores_table.pack(fill=tk.X, padx=20, pady=10)

        # Строка статуса
        self.create_status_bar()

        # Обновление таблицы рекордов
        self.update_high_scores()

    def create_title_frame(self):
        """Создание заголовка"""
        title_frame = tk.Frame(self.root, bg=COLOR_SCHEME['dark'])
        title_frame.pack(fill=tk.X, padx=20, pady=10)

        title_label = tk.Label(
            title_frame,
            text="Тест скорости печати",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg=COLOR_SCHEME['dark']
        )
        title_label.pack(pady=15)

    def create_status_bar(self):
        """Создание строки статуса"""
        self.status_var = tk.StringVar()
        self.status_var.set("Готов к тесту. Нажмите 'Начать тест'")

        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=('Arial', 10),
            bg=COLOR_SCHEME['dark'],
            fg='white',
            anchor=tk.W,
            relief=tk.SUNKEN,
            bd=1
        )
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)

    def setup_bindings(self):
        """Настройка обработчиков событий"""
        self.input_area.bind_key_release(self.on_key_release)
        self.root.bind('<Control-n>', lambda e: self.new_text())
        self.root.bind('<Control-r>', lambda e: self.reset_test())

    def start_test(self):
        """Начать тестирование"""
        sample_text = self.typing_test.start_test()

        # Обновление интерфейса
        self.text_display.set_text(sample_text)
        self.input_area.clear_text()
        self.input_area.set_focus()
        self.input_area.set_enabled(True)

        self.control_buttons.set_start_enabled(False)
        self.status_var.set("Тест начался! Печатайте текст выше...")

        # Запуск таймера
        self.update_timer()

    def reset_test(self):
        """Сбросить тест"""
        self.typing_test.test_active = False
        self.typing_test.start_time = None

        self.input_area.clear_text()
        self.text_display.clear_text()

        self.stats_frame.update_stats(0, 0, 0, 0)
        self.control_buttons.set_start_enabled(True)
        self.status_var.set("Тест сброшен. Готов к новому тесту.")

    def new_text(self):
        """Выбрать новый текст"""
        self.reset_test()
        self.start_test()

    def on_key_release(self, event):
        """Обработка отпускания клавиши"""
        if not self.typing_test.test_active:
            return

        input_text = self.input_area.get_text()

        # Проверка символов
        self.typing_test.check_character(input_text)

        # Обновление статистики
        wpm, accuracy = self.typing_test.calculate_stats()
        elapsed_time = self.typing_test.get_elapsed_time()
        progress = self.typing_test.get_progress(input_text)

        # Обновление интерфейса
        self.stats_frame.update_stats(wpm, accuracy, elapsed_time, progress)

        # Проверка завершения
        if self.typing_test.is_test_complete(input_text):
            self.finish_test(wpm, accuracy)

    def update_timer(self):
        """Обновление таймера"""
        if self.typing_test.test_active and self.typing_test.start_time:
            elapsed_time = self.typing_test.get_elapsed_time()
            self.stats_frame.update_timer(elapsed_time)
            self.root.after(1000, self.update_timer)

    def finish_test(self, wpm: float, accuracy: float):
        """Завершить тест"""
        self.typing_test.test_active = False

        # Добавить в рекорды
        self.score_manager.add_score(wpm, accuracy)
        self.update_high_scores()

        # Показать результаты
        self.show_results(wpm, accuracy)

        self.status_var.set(f"Тест завершен! Ваш результат: {int(wpm)} WPM")
        self.control_buttons.set_start_enabled(True)

    def show_results(self, wpm: float, accuracy: float):
        """Показать диалог с результатами"""
        messagebox.showinfo(
            "Тест завершен!",
            f"Поздравляем! Тест пройден.\n\n"
            f"Скорость печати: {int(wpm)} WPM\n"
            f"Точность: {accuracy:.1f}%\n\n"
            f"Средняя скорость: 40 WPM\n"
            f"Хорошая скорость: 60+ WPM\n"
            f"Отличная скорость: 100+ WPM"
        )

    def update_high_scores(self):
        """Обновление таблицы рекордов"""
        top_scores = self.score_manager.get_top_scores()
        self.scores_table.update_scores(top_scores)

    def run(self):
        """Запуск приложения"""
        self.root.mainloop()