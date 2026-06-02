import tkinter as tk
from tkinter import messagebox
import random
import os


class HangmanGame:
    """
    Класс для игры 'Виселица' с графическим интерфейсом.

    Attributes:
        root (tk.Tk): Главное окно приложения
        words (list): Список слов для игры
        secret_word (str): Загаданное слово
        guessed_letters (set): Множество угаданных букв
        wrong_letters (set): Множество неправильных букв
        wrong_attempts (int): Количество ошибок
        max_wrong_attempts (int): Максимальное количество ошибок
        game_over (bool): Флаг окончания игры
        canvas (tk.Canvas): Холст для рисования виселицы
        letter_buttons (dict): Словарь кнопок букв
    """

    def __init__(self, root):
        """
        Инициализация игры Виселица.

        Args:
            root (tk.Tk): Корневое окно приложения
        """
        self.root = root
        self.root.title("Виселица")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        self.words = self.load_words("words.txt")
        if not self.words:
            self.words = ["ПРОГРАММИРОВАНИЕ", "КОМПЬЮТЕР", "ПИТОН", "ВИСЕЛИЦА",
                          "АЛГОРИТМ", "ПРОГРАММА", "ИНТЕРФЕЙС", "ГРАФИКА"]

        self.new_game()
        self.create_widgets()

    def load_words(self, filename):
        """
        Загружает слова из файла 'words.txt' или создает файл по умолчанию.

        Особенности:
        - Проверяет существование файла
        - Автоматически создает файл с примерами слов при отсутствии
        - Обрабатывает ошибки чтения/записи
        - Приводит все слова к верхнему регистру
        """
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as file:
                    words = [line.strip().upper() for line in file if line.strip()]
                return words
            else:
                # Создаем файл с примерами слов, если он не существует
                with open(filename, 'w', encoding='utf-8') as file:
                    default_words = ["ПРОГРАММИРОВАНИЕ", "КОМПЬЮТЕР", "ПИТОН", "ВИСЕЛИЦА",
                                     "АЛГОРИТМ", "ПРОГРАММА", "ИНТЕРФЕЙС", "ГРАФИКА"]
                    for word in default_words:
                        file.write(word + '\n')
                return default_words
        except Exception as e:
            print(f"Ошибка загрузки слов: {e}")
            return None

    def new_game(self):
        """
        Сбрасывает состояние для новой партии:
        1. Выбирает случайное слово
        2. Очищает множества букв
        3. Сбрасывает счетчик ошибок
        4. Снимает флаг окончания игры
        """
        self.secret_word = random.choice(self.words)
        self.guessed_letters = set()
        self.wrong_letters = set()
        self.max_wrong_attempts = 7
        self.wrong_attempts = 0
        self.game_over = False

    def create_widgets(self):
        """Создает и размещает все элементы графического интерфейса."""
        main_frame = tk.Frame(self.root, bg='lightblue')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.gallows_frame = tk.Frame(main_frame, bg='white', width=300, height=400)
        self.gallows_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.gallows_frame.pack_propagate(False)

        self.canvas = tk.Canvas(self.gallows_frame, bg='white', width=280, height=380)
        self.canvas.pack(pady=10)

        right_frame = tk.Frame(main_frame, bg='lightblue')
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.word_label = tk.Label(right_frame, text="", font=("Arial", 24),
                                   bg='lightblue', fg='darkblue')
        self.word_label.pack(pady=20)

        wrong_frame = tk.Frame(right_frame, bg='lightblue')
        wrong_frame.pack(pady=10)

        tk.Label(wrong_frame, text="Неправильные буквы:",
                 font=("Arial", 12), bg='lightblue').pack()
        self.wrong_label = tk.Label(wrong_frame, text="", font=("Arial", 14),
                                    bg='lightblue', fg='red')
        self.wrong_label.pack()

        letters_frame = tk.Frame(right_frame, bg='lightblue')
        letters_frame.pack(pady=20)

        self.letter_buttons = {}
        russian_letters = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

        for i, letter in enumerate(russian_letters):
            row = i // 7
            col = i % 7
            btn = tk.Button(letters_frame, text=letter, font=("Arial", 12),
                            width=3, height=2,
                            command=lambda l=letter: self.guess_letter(l))
            btn.grid(row=row, column=col, padx=2, pady=2)
            self.letter_buttons[letter] = btn

        new_game_btn = tk.Button(right_frame, text="Новая игра",
                                 font=("Arial", 14), bg='lightgreen',
                                 command=self.start_new_game)
        new_game_btn.pack(pady=10)

        self.update_display()

    def update_display(self):
        """
        Функция обновляет все элементы интерфейса:
        1. Формирует строку слова с угаданными буквами
            Пример: "П Р О Г _ _ _ М И Р О В А Н И Е"
        2. Обновляет список неправильных букв
        3. Изменяет состояние кнопок букв:
            - Нерабочие (серые): уже использованные буквы
            - Рабочие: доступные для выбора
        4. Перерисовывает виселицу
        5. Проверяет условия окончания
        """
        display_word = ""
        for letter in self.secret_word:
            if letter in self.guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        self.word_label.config(text=display_word.strip())

        self.wrong_label.config(text=", ".join(sorted(self.wrong_letters)))

        for letter, button in self.letter_buttons.items():
            if letter in self.guessed_letters or letter in self.wrong_letters:
                button.config(state=tk.DISABLED, bg='lightgray')
            else:
                button.config(state=tk.NORMAL)
                try:
                    button.config(bg='SystemButtonFace')
                except tk.TclError:
                    button.config(bg='#f0f0f0')

        self.draw_gallows()
        self.check_game_over()

    def draw_gallows(self):
        """
        Рисует виселицу и человечка в зависимости от количества ошибок.
        """
        self.canvas.delete("all")

        # Рисуем виселицу
        self.canvas.create_line(50, 350, 150, 350, width=3)
        self.canvas.create_line(100, 350, 100, 50, width=3)
        self.canvas.create_line(100, 50, 200, 50, width=3)
        self.canvas.create_line(200, 50, 200, 100, width=2)

        # Рисуем человечка в зависимости от количества ошибок
        if self.wrong_attempts >= 1:
            self.canvas.create_oval(180, 100, 220, 140, width=2)

        if self.wrong_attempts >= 2:
            self.canvas.create_line(200, 140, 200, 200, width=2)

        if self.wrong_attempts >= 3:
            self.canvas.create_line(200, 160, 170, 140, width=2)

        if self.wrong_attempts >= 4:
            self.canvas.create_line(200, 160, 230, 140, width=2)

        if self.wrong_attempts >= 5:
            self.canvas.create_line(200, 200, 170, 230, width=2)

        if self.wrong_attempts >= 6:
            self.canvas.create_line(200, 200, 230, 230, width=2)

        if self.wrong_attempts >= 7:
            self.canvas.create_line(190, 115, 195, 120, width=2)
            self.canvas.create_line(205, 115, 210, 120, width=2)
            self.canvas.create_line(195, 130, 205, 130, width=2)

    def guess_letter(self, letter):
        """
        Логика обработки выбора буквы:

        1. Проверка состояния игры
            - Если игра окончена → сообщение
        2. Проверка повторного использования
            - Если буква уже была → предупреждение
        3. Проверка наличия в слове
            - Есть в слове → добавляем в guessed_letters
            - Нет в слове → добавляем в wrong_letters, увеличиваем счетчик
        4. Обновление интерфейса
        """
        if self.game_over:
            messagebox.showwarning("Игра окончена", "Игра уже завершена. Начните новую игру.")
            return

        if letter in self.guessed_letters or letter in self.wrong_letters:
            messagebox.showwarning("Повторная буква", f"Буква '{letter}' уже была использована.")
            return

        if letter in self.secret_word:
            self.guessed_letters.add(letter)
        else:
            self.wrong_letters.add(letter)
            self.wrong_attempts += 1

        self.update_display()

    def check_game_over(self):
        """
        Проверяет условия окончания игры и показывает соответствующие сообщения.
        """
        if all(letter in self.guessed_letters for letter in self.secret_word):
            self.game_over = True
            messagebox.showinfo("Поздравляем!",
                                f"Вы выиграли! Загаданное слово: {self.secret_word}")

        elif self.wrong_attempts >= self.max_wrong_attempts:
            self.game_over = True
            messagebox.showinfo("Игра окончена",
                                f"Вы проиграли! Загаданное слово: {self.secret_word}")

    def start_new_game(self):
        """Начинает новую игру, сбрасывая все параметры."""
        self.new_game()
        self.update_display()


def main():
    """
    Главная функция приложения.
    Создает главное окно и запускает игру Виселица.
    """
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()

main()