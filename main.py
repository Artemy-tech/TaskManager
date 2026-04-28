import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

class RandomTaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")
        
        # Предопределенные задачи с категориями
        self.default_tasks = {
            "учеба": [
                "Прочитать статью",
                "Решить 5 задач по математике",
                "Выучить 10 новых слов",
                "Посмотреть обучающее видео",
                "Написать конспект лекции"
            ],
            "спорт": [
                "Сделать зарядку",
                "Пробежать 3 км",
                "Сделать 50 приседаний",
                "Йога 30 минут",
                "Растяжка 15 минут"
            ],
            "работа": [
                "Проверить почту",
                "Составить отчет",
                "Провести совещание",
                "Обновить документацию",
                "Ответить клиентам"
            ]
        }
        
        self.history = []
        self.categories = list(self.default_tasks.keys())
        
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        # Главный фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Заголовок
        title_label = ttk.Label(main_frame, text="Random Task Generator", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Фрейм для добавления задачи
        add_frame = ttk.LabelFrame(main_frame, text="Добавить новую задачу", padding="10")
        add_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(add_frame, text="Задача:").grid(row=0, column=0, sticky=tk.W)
        self.task_entry = ttk.Entry(add_frame, width=30)
        self.task_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(add_frame, text="Категория:").grid(row=0, column=2, sticky=tk.W)
        self.category_var = tk.StringVar(value=self.categories[0])
        self.category_combobox = ttk.Combobox(add_frame, textvariable=self.category_var, 
                                              values=self.categories, width=15)
        self.category_combobox.grid(row=0, column=3, padx=5)
        
        ttk.Button(add_frame, text="Добавить", command=self.add_task).grid(row=0, column=4, padx=5)
        
        # Фрейм для генерации задачи
        gen_frame = ttk.LabelFrame(main_frame, text="Генерация задачи", padding="10")
        gen_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(gen_frame, text="Фильтр по категории:").grid(row=0, column=0, sticky=tk.W)
        self.filter_var = tk.StringVar(value="Все")
        filter_values = ["Все"] + self.categories
        self.filter_combobox = ttk.Combobox(gen_frame, textvariable=self.filter_var,
                                            values=filter_values, width=15)
        self.filter_combobox.grid(row=0, column=1, padx=5)
        
        ttk.Button(gen_frame, text="Сгенерировать задачу", 
                  command=self.generate_task).grid(row=0, column=2, padx=10)
        
        # Отображение сгенерированной задачи
        self.task_label = ttk.Label(gen_frame, text="", font=('Arial', 12))
        self.task_label.grid(row=0, column=3, padx=10)
        
        # История задач
        history_frame = ttk.LabelFrame(main_frame, text="История задач", padding="10")
        history_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Создаем Treeview для истории
        columns = ('Время', 'Категория', 'Задача')
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=150)
        
        self.history_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Кнопка очистки истории
        ttk.Button(history_frame, text="Очистить историю", 
                  command=self.clear_history).grid(row=1, column=0, pady=10)
    
    def add_task(self):
        task = self.task_entry.get().strip()
        category = self.category_var.get()
        
        if not task:
            messagebox.showwarning("Предупреждение", "Задача не может быть пустой!")
            return
        
        if category not in self.default_tasks:
            self.default_tasks[category] = []
        
        self.default_tasks[category].append(task)
        self.task_entry.delete(0, tk.END)
        
        # Обновляем категории в комбобоксах
        self.categories = list(self.default_tasks.keys())
        self.category_combobox['values'] = self.categories
        self.filter_combobox['values'] = ["Все"] + self.categories
        
        messagebox.showinfo("Успех", f"Задача '{task}' добавлена в категорию '{category}'")
        self.save_data()
    
    def generate_task(self):
        filter_category = self.filter_var.get()
        
        if filter_category == "Все":
            # Выбираем случайную категорию и задачу
            category = random.choice(list(self.default_tasks.keys()))
            task = random.choice(self.default_tasks[category])
        else:
            category = filter_category
            if not self.default_tasks.get(category):
                messagebox.showwarning("Предупреждение", 
                                     f"Нет задач в категории '{category}'")
                return
            task = random.choice(self.default_tasks[category])
        
        # Отображаем задачу
        self.task_label.config(text=f"{category.upper()}: {task}")
        
        # Добавляем в историю
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append({
            'time': timestamp,
            'category': category,
            'task': task
        })
        
        # Обновляем отображение истории
        self.history_tree.insert('', 0, values=(timestamp, category, task))
        
        # Сохраняем данные
        self.save_data()
    
    def clear_history(self):
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить историю?"):
            self.history = []
            for item in self.history_tree.get_children():
                self.history_tree.delete(item)
            self.save_data()
    
    def save_data(self):
        data = {
            'tasks': self.default_tasks,
            'history': self.history
        }
        with open('tasks.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_data(self):
        if os.path.exists('tasks.json'):
            try:
                with open('tasks.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.default_tasks = data.get('tasks', self.default_tasks)
                    self.history = data.get('history', [])
                    
                    # Обновляем категории
                    self.categories = list(self.default_tasks.keys())
                    self.category_combobox['values'] = self.categories
                    self.filter_combobox['values'] = ["Все"] + self.categories
                    
                    # Загружаем историю в treeview
                    for entry in self.history:
                        self.history_tree.insert('', 'end', values=(
                            entry['time'], entry['category'], entry['task']
                        ))
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка при загрузке данных: {e}")

def main():
    root = tk.Tk()
    app = RandomTaskGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
