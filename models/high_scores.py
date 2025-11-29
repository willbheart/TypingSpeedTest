"""
Модель для управления рекордами
"""

import json
import os
from typing import List, Dict, Any
from datetime import datetime


class HighScoreManager:
    """Класс для управления рекордами скорости печати"""

    def __init__(self, filename: str = "high_scores.json"):
        self.filename = filename
        self.high_scores = self.load_scores()

    def load_scores(self) -> List[Dict[str, Any]]:
        """
        Загрузить рекорды из файла

        Returns:
            List[Dict]: Список рекордов
        """
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def save_scores(self) -> bool:
        """
        Сохранить рекорды в файл

        Returns:
            bool: True если сохранение успешно
        """
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.high_scores, f, ensure_ascii=False, indent=2)
            return True
        except IOError:
            return False

    def add_score(self, wpm: float, accuracy: float) -> None:
        """
        Добавить новый рекорд

        Args:
            wpm: Скорость в словах в минуту
            accuracy: Точность в %
        """
        score = {
            'wpm': round(wpm),
            'accuracy': round(accuracy, 1),
            'date': datetime.now().strftime("%d.%m.%Y %H:%M")
        }
        self.high_scores.append(score)
        # Сортировка по WPM (по убыванию)
        self.high_scores.sort(key=lambda x: x['wpm'], reverse=True)
        # Оставить только топ-10
        self.high_scores = self.high_scores[:10]
        self.save_scores()

    def get_top_scores(self, count: int = 5) -> List[Dict[str, Any]]:
        """
        Получить лучшие рекорды

        Args:
            count: Количество возвращаемых рекордов

        Returns:
            List[Dict]: Список рекордов
        """
        return self.high_scores[:count]

    def get_best_score(self) -> Dict[str, Any]:
        """
        Получить лучший рекорд

        Returns:
            Dict: Лучший рекорд или пустой словарь
        """
        return self.high_scores[0] if self.high_scores else {}

    def clear_scores(self) -> None:
        """Очистить все рекорды"""
        self.high_scores = []
        self.save_scores()