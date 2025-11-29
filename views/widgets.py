"""
Кастомные виджеты для приложения
"""

import tkinter as tk
from tkinter import ttk
from typing import List, Dict, Any, Callable

from utils.constants import COLOR_SCHEME


class StatsFrame(tk.Frame):
    """Фрейм для отображения статистики"""

    def __init__(self, parent):
        super().__init__(parent, bg=COLOR_SCHEME['light'], relief=tk.RAISED, bd=2)
        self.create_widgets()

    def create_widgets(self):
        """Создание элементов статистики"""
        # WPM
        self.wpm_label = tk.Label(
            self,
            text="Скорость: 0 WPM",
            font=('Arial', 14, 'bold'),
            bg=COLOR_SCHEME['light'],
            fg=COLOR_SCHEME['primary']
        )
        self.wpm_label.pack(side=tk.LEFT, padx=20, pady=10)

        # Точность
        self.accuracy_label = tk.Label(
            self,
            text="Точность: 0%",
            font=('Arial', 14, 'bold'),
            bg=COLOR_SCHEME['light'],
            fg=COLOR_SCHEME['success']
        )
        self.accuracy_label.pack(side=tk.LEFT, padx=20, pady=10)

        # Таймер
        self.timer_label = tk.Label(
            self,
            text="Время: 0с",
            font=('Arial', 14, 'bold'),
            bg=COLOR_SCHEME['light'],
            fg=COLOR_SCHEME['danger']
        )
        self.timer_label.pack(side=tk.LEFT, padx=20, pady=10)

        # Прогресс
        self.progress_label = tk.Label(
            self,
            text="Прогресс: 0%",
            font=('Arial', 14, 'bold'),
            bg=COLOR_SCHEME['light'],
            fg=COLOR_SCHEME['warning']
        )
        self.progress_label.pack(side=tk.LEFT, padx=20, pady=10)

    def update_stats(self, wpm: float, accuracy: float, elapsed_time: float, progress: float):
        """Обновление статистики"""
        self.wpm_label.config(text=f"Скорость: {int(wpm)} WPM")
        self.accuracy_label.config(text=f"Точность: {accuracy:.1f}%")
        self.timer_label.config(text=f"Время: {int(elapsed_time)}с")
        self.progress_label.config(text=f"Прогресс: {progress:.1f}%")

    def update_timer(self, elapsed_time: float):
        """Обновление только таймера"""
        self.timer_label.config(text=f"Время: {int(elapsed_time)}с")


class TextDisplay(tk.Frame):
    """Область для отображения текста для печати"""

    def __init__(self, parent):
        super().__init__(parent, bg='white')
        self.create_widgets()

    def create_widgets(self):
        """Создание элементов отображения текста"""
        # Метка
        tk.Label(
            self,
            text="Напечатайте этот текст:",
            font=('Arial', 12, 'bold'),
            bg='white'
        ).pack(anchor=tk.W, pady=(0, 5))

        # Текст для печати
        self.text_widget = tk.Text(
            self,
            font=('Arial', 14),
            wrap=tk.WORD,
            height=4,
            bg='#f8f9fa',
            relief=tk.SUNKEN,
            bd=2,
            state=tk.DISABLED
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def set_text(self, text: str):
        """Установить текст для печати"""
        self.text_widget.config(state=tk.NORMAL)
        self.text_widget.delete(1.0, tk.END)
        self.text_widget.insert(1.0, text)
        self.text_widget.config(state=tk.DISABLED)

    def clear_text(self):
        """Очистить текст"""
        self.set_text("")


class InputArea(tk.Frame):
    """Область для ввода текста"""

    def __init__(self, parent):
        super().__init__(parent, bg=COLOR_SCHEME['background'])
        self.key_release_callback = None
        self.create_widgets()

    def create_widgets(self):
        """Создание элементов ввода"""
        tk.Label(
            self,
            text="Введите текст здесь:",
            font=('Arial', 12, 'bold'),
            bg=COLOR_SCHEME['background']
        ).pack(anchor=tk.W, pady=(0, 5))

        self.text_widget = tk.Text(
            self,
            font=('Arial', 14),
            wrap=tk.WORD,
            height=4,
            bg='white',
            relief=tk.SUNKEN,
            bd=2
        )
        self.text_widget.pack(fill=tk.X, padx=5, pady=5)

    def bind_key_release(self, callback: Callable):
        """Установить обработчик отпускания клавиши"""
        self.key_release_callback = callback
        self.text_widget.bind('<KeyRelease>', self._on_key_release)

    def _on_key_release(self, event):
        """Внутренний обработчик событий"""
        if self.key_release_callback:
            self.key_release_callback(event)

    def get_text(self) -> str:
        """Получить введенный текст"""
        return self.text_widget.get(1.0, tk.END).strip()

    def clear_text(self):
        """Очистить текст"""
        self.text_widget.delete(1.0, tk.END)

    def set_focus(self):
        """Установить фокус на поле ввода"""
        self.text_widget.focus_set()

    def set_enabled(self, enabled: bool):
        """Включить/отключить поле ввода"""
        state = tk.NORMAL if enabled else tk.DISABLED
        self.text_widget.config(state=state)


class ControlButtons(tk.Frame):
    """Панель кнопок управления"""

    def __init__(self, parent):
        super().__init__(parent, bg=COLOR_SCHEME['background'])
        self.start_callback = None
        self.reset_callback = None
        self.new_text_callback = None
        self.create_widgets()

    def create_widgets(self):
        """Создание кнопок"""
        # Кнопка начала теста
        self.start_button = tk.Button(
            self,
            text="Начать тест",
            font=('Arial', 12, 'bold'),
            command=self._on_start,
            bg=COLOR_SCHEME['success'],
            fg='white',
            padx=20,
            pady=10
        )
        self.start_button.pack(side=tk.LEFT, padx=10)

        # Кнопка сброса
        reset_button = tk.Button(
            self,
            text="Сброс",
            font=('Arial', 12),
            command=self._on_reset,
            bg=COLOR_SCHEME['danger'],
            fg='white',
            padx=20,
            pady=10
        )
        reset_button.pack(side=tk.LEFT, padx=10)

        # Кнопка новых текстов
        new_text_button = tk.Button(
            self,
            text="Другой текст",
            font=('Arial', 12),
            command=self._on_new_text,
            bg=COLOR_SCHEME['primary'],
            fg='white',
            padx=20,
            pady=10
        )
        new_text_button.pack(side=tk.LEFT, padx=10)

    def set_start_callback(self, callback: Callable):
        """Установить обработчик для кнопки Start"""
        self.start_callback = callback

    def set_reset_callback(self, callback: Callable):
        """Установить обработчик для кнопки Reset"""
        self.reset_callback = callback

    def set_new_text_callback(self, callback: Callable):
        """Установить обработчик для кнопки New Text"""
        self.new_text_callback = callback

    def _on_start(self):
        if self.start_callback:
            self.start_callback()

    def _on_reset(self):
        if self.reset_callback:
            self.reset_callback()

    def _on_new_text(self):
        if self.new_text_callback:
            self.new_text_callback()

    def set_start_enabled(self, enabled: bool):
        """Включить/отключить кнопку Start"""
        state = tk.NORMAL if enabled else tk.DISABLED
        self.start_button.config(state=state)


class HighScoresTable(tk.Frame):
    """Таблица рекордов"""

    def __init__(self, parent):
        super().__init__(parent, bg=COLOR_SCHEME['background'])
        self.create_widgets()

    def create_widgets(self):
        """Создание таблицы рекордов"""
        tk.Label(
            self,
            text="Лучшие результаты:",
            font=('Arial', 14, 'bold'),
            bg=COLOR_SCHEME['background']
        ).pack(anchor=tk.W, pady=(0, 5))

        # Таблица рекордов
        columns = ('#', 'WPM', 'Точность', 'Дата')
        self.treeview = ttk.Treeview(
            self,
            columns=columns,
            show='headings',
            height=6
        )

        # Настройка колонок
        for col in columns:
            self.treeview.heading(col, text=col)

        self.treeview.column('#', width=50)
        self.treeview.column('WPM', width=100)
        self.treeview.column('Точность', width=100)
        self.treeview.column('Дата', width=150)

        self.treeview.pack(fill=tk.X)

    def update_scores(self, scores: List[Dict[str, Any]]):
        """Обновить таблицу рекордов"""
        # Очистка таблицы
        for item in self.treeview.get_children():
            self.treeview.delete(item)

        # Заполнение новыми данными
        for i, score in enumerate(scores, 1):
            self.treeview.insert(
                '', 'end',
                values=(
                    i,
                    score['wpm'],
                    f"{score['accuracy']}%",
                    score['date']
                )
            )