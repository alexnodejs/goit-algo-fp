"""
Реалізація фрактала "дерево Піфагора" за допомогою рекурсії
"""

import math
import matplotlib.pyplot as plt
import numpy as np


class PythagorasTree:
    """Клас для створення фрактала 'дерево Піфагора'"""
    
    def __init__(self, initial_size=100, angle=45, reduction_factor=0.75):
        """
        Ініціалізація параметрів дерева
        
        :param initial_size: початковий розмір стовбура
        :param angle: кут між гілками (в градусах)
        :param reduction_factor: коефіцієнт зменшення довжини гілок
        """
        self.initial_size = initial_size
        self.angle = angle
        self.reduction_factor = reduction_factor
        self.branches = []
        
    def _draw_branch(self, x_start, y_start, length, angle_deg, level, max_level):
        """
        Рекурсивне малювання гілки дерева
        
        :param x_start: початкова x-координата
        :param y_start: початкова y-координата
        :param length: довжина гілки
        :param angle_deg: кут нахилу гілки (в градусах)
        :param level: поточний рівень рекурсії
        :param max_level: максимальний рівень рекурсії
        """
        if level > max_level:
            return
        
        angle_rad = math.radians(angle_deg)
        x_end = x_start + length * math.sin(angle_rad)
        y_end = y_start + length * math.cos(angle_rad)
        
        color_intensity = 1 - (level / max_level) * 0.7
        line_width = max(1, 5 * (1 - level / max_level))
        
        self.branches.append({
            'start': (x_start, y_start),
            'end': (x_end, y_end),
            'level': level,
            'color': (color_intensity * 0.5, color_intensity * 0.3, 0),
            'width': line_width
        })
        
        new_length = length * self.reduction_factor
        
        self._draw_branch(x_end, y_end, new_length, 
                         angle_deg - self.angle, 
                         level + 1, max_level)
        
        self._draw_branch(x_end, y_end, new_length, 
                         angle_deg + self.angle, 
                         level + 1, max_level)
    
    def draw(self, level):
        """
        Малювання дерева Піфагора
        
        :param level: рівень рекурсії
        """
        self.branches = []
        
        fig, ax = plt.subplots(1, 1, figsize=(12, 10))
        
        self._draw_branch(0, 0, self.initial_size, 0, 1, level)
        
        for branch in self.branches:
            x_coords = [branch['start'][0], branch['end'][0]]
            y_coords = [branch['start'][1], branch['end'][1]]
            
            depth_ratio = branch['level'] / level
            
            if depth_ratio < 0.5:
                color = plt.cm.copper(0.3 + depth_ratio * 0.4)
            else:
                color = plt.cm.YlGn(0.3 + (depth_ratio - 0.5) * 1.4)
            
            ax.plot(x_coords, y_coords, 
                   color=color,
                   linewidth=branch['width'],
                   solid_capstyle='round')
        
        all_points = [(b['start'], b['end']) for b in self.branches]
        if all_points:
            xs = [p[0] for points in all_points for p in points]
            ys = [p[1] for points in all_points for p in points]
            
            margin = self.initial_size * 0.3
            ax.set_xlim(min(xs) - margin, max(xs) + margin)
            ax.set_ylim(min(ys) - margin, max(ys) + margin)
        
        ax.set_aspect('equal')
        ax.set_facecolor('#f0f8ff')
        
        ground_y = -self.initial_size * 0.1
        ax.axhspan(ymin=ax.get_ylim()[0], ymax=ground_y, 
                  facecolor='#8B7355', alpha=0.3)
        
        ax.set_title(f'Фрактальне дерево Піфагора (рівень: {level}, кут: {self.angle}°)', 
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.2, linestyle='--')
        ax.set_xlabel('X', fontsize=12)
        ax.set_ylabel('Y', fontsize=12)
        
        info_text = f'Початкова довжина: {self.initial_size}\n'
        info_text += f'Кут розгалуження: {self.angle}°\n'
        info_text += f'Коефіцієнт зменшення: {self.reduction_factor}\n'
        info_text += f'Кількість гілок: {len(self.branches)}'
        ax.text(0.02, 0.98, info_text, transform=ax.transAxes, 
                verticalalignment='top', 
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9),
                fontsize=11)
        
        plt.tight_layout()
        plt.show()
        
        return fig
    
    def draw_animated(self, level):
        """
        Анімоване малювання дерева (покрокове)
        """
        import matplotlib.animation as animation
        
        self.branches = []
        
        self._draw_branch(0, 0, self.initial_size, 0, 1, level)
        
        fig, ax = plt.subplots(1, 1, figsize=(12, 10))
        
        all_points = [(b['start'], b['end']) for b in self.branches]
        if all_points:
            xs = [p[0] for points in all_points for p in points]
            ys = [p[1] for points in all_points for p in points]
            
            margin = self.initial_size * 0.3
            ax.set_xlim(min(xs) - margin, max(xs) + margin)
            ax.set_ylim(min(ys) - margin, max(ys) + margin)
        
        ax.set_aspect('equal')
        ax.set_facecolor('#f0f8ff')
        ax.set_title(f'Анімоване дерево Піфагора (рівень: {level})', fontsize=14)
        
        lines = []
        
        def animate(frame):
            if frame < len(self.branches):
                branch = self.branches[frame]
                x_coords = [branch['start'][0], branch['end'][0]]
                y_coords = [branch['start'][1], branch['end'][1]]
                
                depth_ratio = branch['level'] / level
                if depth_ratio < 0.5:
                    color = plt.cm.copper(0.3 + depth_ratio * 0.4)
                else:
                    color = plt.cm.YlGn(0.3 + (depth_ratio - 0.5) * 1.4)
                
                line = ax.plot(x_coords, y_coords,
                             color=color,
                             linewidth=branch['width'],
                             solid_capstyle='round')[0]
                lines.append(line)
            
            return lines
        
        ani = animation.FuncAnimation(fig, animate, frames=len(self.branches),
                                    interval=50, blit=True, repeat=False)
        
        plt.show()
        return ani
    
    def get_statistics(self, level):
        """Повертає статистику про згенероване дерево"""
        self.branches = []
        self._draw_branch(0, 0, self.initial_size, 0, 1, level)
        
        level_counts = {}
        for branch in self.branches:
            lvl = branch['level']
            level_counts[lvl] = level_counts.get(lvl, 0) + 1
        
        stats = {
            'level': level,
            'total_branches': len(self.branches),
            'theoretical_branches': sum(2**i for i in range(level)),
            'initial_size': self.initial_size,
            'angle': self.angle,
            'reduction_factor': self.reduction_factor,
            'branches_by_level': level_counts
        }
        
        return stats


def demo():
    """Демонстрація роботи фрактала"""
    print("=== Фрактальне дерево Піфагора ===")
    print("Дерево буде побудовано за допомогою рекурсії.")
    print("Кожна гілка розгалужується на дві менші гілки.\n")
    
    while True:
        try:
            level = input("Введіть рівень рекурсії (1-12, рекомендовано 7-10): ")
            level = int(level)
            if 1 <= level <= 12:
                break
            else:
                print("Рівень має бути від 1 до 12")
        except ValueError:
                print("Введіть ціле число")
        except KeyboardInterrupt:
            print("\nВихід...")
            return
    
    print("\nКут розгалуження (типово 25°):")
    print("  15° - вузькі розгалуження")
    print("  25° - класичне дерево")
    print("  35° - широкі розгалуження")
    print("  45° - дуже широке дерево")
    
    angle_input = input("Введіть кут (або Enter для 25°): ").strip()
    if angle_input:
        try:
            angle = float(angle_input)
            if not 10 <= angle <= 60:
                print("Використовуємо стандартний кут 25°")
                angle = 25
        except ValueError:
            print("Використовуємо стандартний кут 25°")
            angle = 25
    else:
        angle = 25
    
    reduction_input = input("Коефіцієнт зменшення гілок (0.5-0.9, Enter для 0.75): ").strip()
    if reduction_input:
        try:
            reduction = float(reduction_input)
            if not 0.5 <= reduction <= 0.9:
                print("Використовуємо стандартний коефіцієнт 0.75")
                reduction = 0.75
        except ValueError:
            print("Використовуємо стандартний коефіцієнт 0.75")
            reduction = 0.75
    else:
        reduction = 0.75
    
    print(f"\nМалюємо дерево з рівнем {level}, кутом {angle}° та коефіцієнтом {reduction}...")
    
    tree = PythagorasTree(initial_size=100, angle=angle, reduction_factor=reduction)
    
    stats = tree.get_statistics(level)
    print(f"\nСтатистика дерева:")
    print(f"  - Кількість гілок: {stats['total_branches']}")
    print(f"  - Теоретична кількість: {stats['theoretical_branches']}")
    print(f"  - Гілки за рівнями:")
    for lvl in sorted(stats['branches_by_level'].keys()):
        print(f"    Рівень {lvl}: {stats['branches_by_level'][lvl]} гілок")
    
    print("\nЗакрийте вікно з графіком для завершення...")
    
    tree.draw(level)
    
    print("\nЗавершено!")


if __name__ == "__main__":
    demo()
    