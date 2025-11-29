"""
Модель для тестирования скорости печати
"""

import time
import random
from typing import Tuple, List


class TypingTest:
    """Класс для управления тестом скорости печати"""

    def __init__(self, text_samples: List[str]):
        self.text_samples = text_samples
        self.current_text = ""
        self.start_time = None
        self.test_active = False
        self.typed_chars = 0
        self.correct_chars = 0

    def start_test(self) -> str:
        """
        Начать новый тест

        Returns:
            str: Текст для печати
        """
        self.current_text = random.choice(self.text_samples)
        self.start_time = time.time()
        self.test_active = True
        self.typed_chars = 0
        self.correct_chars = 0
        return self.current_text

    def check_character(self, input_text: str) -> Tuple[int, int]:
        """
        Проверить введенные символы

        Args:
            input_text: Введенный текст

        Returns:
            Tuple[int, int]: (всего символов, правильных символов)
        """
        if not self.test_active:
            return 0, 0

        self.typed_chars = len(input_text)
        self.correct_chars = sum(
            1 for i, char in enumerate(input_text)
            if i < len(self.current_text) and char == self.current_text[i]
        )

        return self.typed_chars, self.correct_chars

    def calculate_stats(self) -> Tuple[float, float]:
        """
        Рассчитать статистику WPM и точность

        Returns:
            Tuple[float, float]: (WPM, точность в %)
        """
        if not self.start_time:
            return 0.0, 0.0

        elapsed_time = time.time() - self.start_time
        if elapsed_time == 0:
            return 0.0, 0.0

        # WPM (слов в минуту) - 5 символов = 1 слово
        wpm = (self.correct_chars / 5) / (elapsed_time / 60)

        # Точность
        accuracy = (self.correct_chars / self.typed_chars * 100) if self.typed_chars > 0 else 0.0

        return wpm, accuracy

    def is_test_complete(self, input_text: str) -> bool:
        """
        Проверить завершен ли тест

        Args:
            input_text: Введенный текст

        Returns:
            bool: True если тест завершен
        """
        return input_text == self.current_text

    def get_elapsed_time(self) -> float:
        """Получить прошедшее время теста"""
        if not self.start_time:
            return 0.0
        return time.time() - self.start_time

    def get_progress(self, input_text: str) -> float:
        """
        Получить прогресс теста в процентах

        Args:
            input_text: Введенный текст

        Returns:
            float: Прогресс в %
        """
        if not self.current_text:
            return 0.0
        return (len(input_text) / len(self.current_text)) * 100