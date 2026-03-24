import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk

def draw_3d_ice_fractal_lsystem(depth, total_length=16.0):
    fig = plt.figure(figsize=(14, 12))
    ax = fig.add_subplot(111, projection='3d')
    ax.set_title(f"3D Ледяной фрактал (L-система, глубина: {depth})", fontsize=16, fontweight='bold')
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_zlabel('Z', fontsize=12)
    
    # Функции для поворотов в 3D
    def rotate_vector_3d(v, axis, angle_degrees):
        """Поворот вектора вокруг заданной оси"""
        angle = np.radians(angle_degrees)
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        
        if axis == 'x':  # Поворот вокруг оси X
            return np.array([
                v[0],
                v[1] * cos_a - v[2] * sin_a,
                v[1] * sin_a + v[2] * cos_a
            ])
        elif axis == 'y':  # Поворот вокруг оси Y
            return np.array([
                v[0] * cos_a + v[2] * sin_a,
                v[1],
                -v[0] * sin_a + v[2] * cos_a
            ])
        elif axis == 'z':  # Поворот вокруг оси Z
            return np.array([
                v[0] * cos_a - v[1] * sin_a,
                v[0] * sin_a + v[1] * cos_a,
                v[2]
            ])
        return v
    
    def generate_l_system_3d(depth):
        """Генерация L-системы для 3D фрактала"""
        if depth == 0:
            return "F"
        
        axiom = "F"
        for _ in range(depth):
            new_axiom = ""
            for char in axiom:
                if char == 'F':
                    new_axiom += 'F-F+F-F+F-F'
                else:
                    new_axiom += char
            axiom = new_axiom
        return axiom
    
    def calculate_3d_segment_lengths(total_length, depth):
        """Расчет длин сегментов для 3D фрактала"""
        if depth == 0:
            return [total_length]

        stack = []
        lengths = []
        stack.append((depth, total_length))
        
        while stack:
            current_depth, current_length = stack.pop()
            
            if current_depth == 0:
                lengths.append(current_length)
                continue
            
            # Структура ледяного фрактала
            stack.append((current_depth - 1, current_length / 2))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 2))
        
        return lengths
    
    # Генерируем L-систему
    l_string = generate_l_system_3d(depth)
    segment_lengths = calculate_3d_segment_lengths(total_length, depth)
    
    # Инициализация состояния черепашки в 3D
    class Turtle3D:
        def __init__(self):
            self.position = np.array([0.0, 0.0, 0.0])
            self.direction = np.array([1.0, 0.0, 0.0])  # Начальное направление вдоль оси X
            self.lines = []
            self.stack = []  # Стек для сохранения состояний
            
        def forward(self, length):
            """Движение вперед"""
            new_position = self.position + self.direction * length
            self.lines.append((self.position.copy(), new_position.copy()))
            self.position = new_position
            
        def rotate_x(self, angle):
            """Поворот вокруг оси X"""
            self.direction = rotate_vector_3d(self.direction, 'x', angle)
            
        def rotate_y(self, angle):
            """Поворот вокруг оси Y"""
            self.direction = rotate_vector_3d(self.direction, 'y', angle)
            
        def rotate_z(self, angle):
            """Поворот вокруг оси Z"""
            self.direction = rotate_vector_3d(self.direction, 'z', angle)
            
        def push_state(self):
            """Сохранить текущее состояние"""
            self.stack.append((self.position.copy(), self.direction.copy()))
            
        def pop_state(self):
            """Восстановить предыдущее состояние"""
            if self.stack:
                self.position, self.direction = self.stack.pop()
    
    # Создаем 3D черепашку
    turtle_3d = Turtle3D()
    turtle_3d.position = np.array([-total_length/2, 0.0, 0.0])
    
    # Интерпретация L-системы
    length_index = 0
    
    for command in l_string:
        if command == 'F':
            turtle_3d.forward(segment_lengths[length_index])
            length_index += 1
        elif command == '+':
            # В 2D это right(180), в 3D сделаем поворот вокруг Z
            turtle_3d.rotate_z(180)
        elif command == '-':
            # В 2D это left(120), в 3D сделаем поворот вокруг Z
            turtle_3d.rotate_z(-120)
    
    # === Создание 3D снежинки из полученного фрактала ===
    
    def mirror_3d(points, axis='x'):
        """Зеркальное отражение относительно плоскости"""
        mirrored = points.copy()
        if axis == 'x':
            mirrored[:, 0] = -mirrored[:, 0]
        elif axis == 'y':
            mirrored[:, 1] = -mirrored[:, 1]
        elif axis == 'z':
            mirrored[:, 2] = -mirrored[:, 2]
        elif axis == 'xy':
            mirrored[:, 0] = -mirrored[:, 0]
            mirrored[:, 1] = -mirrored[:, 1]
        return mirrored
    
    def rotate_3d_x(points, angle_degrees):
        """Поворот вокруг оси X"""
        angle = np.radians(angle_degrees)
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        rotated = points.copy()
        for i in range(len(points)):
            y = points[i][1]
            z = points[i][2]
            rotated[i][1] = y * cos_a - z * sin_a
            rotated[i][2] = y * sin_a + z * cos_a
        return rotated
    
    def rotate_3d_y(points, angle_degrees):
        """Поворот вокруг оси Y"""
        angle = np.radians(angle_degrees)
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        rotated = points.copy()
        for i in range(len(points)):
            x = points[i][0]
            z = points[i][2]
            rotated[i][0] = x * cos_a + z * sin_a
            rotated[i][2] = -x * sin_a + z * cos_a
        return rotated
    
    # Получаем линии из черепашки
    original_lines = []
    for line in turtle_3d.lines:
        points = np.array(line)
        original_lines.append(points)
    
    # Определяем параметры вращения в зависимости от глубины
    if depth >= 2:
        angle_step = 90
        copies = 1
    elif depth >= 3:
        angle_step = 45
        copies = 3
    elif depth >= 4:
        angle_step = 22.5
        copies = 7
    else:
        angle_step = 0
        copies = 0
    
    # Все линии для отрисовки
    all_lines_to_draw = []
    
    # 1. Исходный фрактал
    for line_points in original_lines:
        all_lines_to_draw.append((line_points, 'main'))
    
    # 2. Копии с вращением вокруг оси X
    for copy_idx in range(1, copies + 1):
        angle = copy_idx * angle_step
        for line_points in original_lines:
            rotated_line = rotate_3d_x(line_points, angle)
            all_lines_to_draw.append((rotated_line, 'main'))
        
        # Вращение в обратную сторону
        if angle <= 180:
            angle_neg = -angle
            for line_points in original_lines:
                rotated_line = rotate_3d_x(line_points, angle_neg)
                all_lines_to_draw.append((rotated_line, 'main'))
    
    # 3. Добавляем вращения вокруг оси Y для объема
    if depth >= 3:
        for copy_idx in range(1, min(3, copies + 1)):
            angle = copy_idx * angle_step * 0.7
            for line_points in original_lines:
                rotated_line = rotate_3d_y(line_points, angle)
                all_lines_to_draw.append((rotated_line, 'main'))
            
            angle_neg = -angle
            for line_points in original_lines:
                rotated_line = rotate_3d_y(line_points, angle_neg)
                all_lines_to_draw.append((rotated_line, 'main'))
    
    # 4. Зеркальные отражения для создания снежинки
    
    # 4.1 Отражение по оси X
    mirrored_lines_x = []
    for line_points, _ in all_lines_to_draw[:len(original_lines)*(copies*2+1)]:
        mirrored_line = mirror_3d(line_points, axis='x')
        mirrored_lines_x.append((mirrored_line, 'mirror_x'))
    all_lines_to_draw.extend(mirrored_lines_x)
    
    # 4.2 Отражение по оси Y
    mirrored_lines_y = []
    for line_points, _ in all_lines_to_draw[:len(original_lines)*(copies*2+1)]:
        mirrored_line = mirror_3d(line_points, axis='y')
        mirrored_lines_y.append((mirrored_line, 'mirror_y'))
    all_lines_to_draw.extend(mirrored_lines_y)
    
    # 4.3 Отражение по оси Z
    mirrored_lines_z = []
    for line_points, part_type in all_lines_to_draw:
        if part_type in ['main', 'mirror_x', 'mirror_y']:
            mirrored_line = mirror_3d(line_points, axis='z')
            mirrored_lines_z.append((mirrored_line, 'mirror_z'))
    all_lines_to_draw.extend(mirrored_lines_z)
    
    # 5. Центральное ядро снежинки
    if depth >= 2:
        center_lines = []
        center_size = total_length * 0.1
        
        for angle in [0, 90, 180, 270]:
            start_center = np.array([0, 0, 0])
            dir_center = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle)), 0])
            end_center = start_center + dir_center * center_size
            center_line = np.array([start_center, end_center])
            
            for z_angle in [0, 30, 60]:
                rotated_center = rotate_vector_3d(center_line.T, 'z', z_angle).T
                center_lines.append((rotated_center, 'center'))
        
        all_lines_to_draw.extend(center_lines)
    
    # Отрисовка всех линий
    line_color = (0.2, 0.5, 0.9, 0.8)
    
    for line_points, part_type in all_lines_to_draw:
        if part_type == 'center':
            linewidth = 1.8
            alpha = 0.9
        else:
            linewidth = 2.0 - depth * 0.1
            if linewidth < 0.8:
                linewidth = 0.8
            alpha = 0.7
        
        ax.plot(
            line_points[:, 0], 
            line_points[:, 1], 
            line_points[:, 2], 
            color=line_color, 
            linewidth=linewidth,
            alpha=alpha,
            solid_capstyle='round'
        )
    
    # Настройка отображения
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Фиксированный масштаб
    fixed_limit = 10.0
    ax.set_xlim([-fixed_limit, fixed_limit])
    ax.set_ylim([-fixed_limit, fixed_limit])
    ax.set_zlim([-fixed_limit, fixed_limit])
    
    # Разметка осей
    ax.set_xticks(np.arange(-10, 11, 2))
    ax.set_yticks(np.arange(-10, 11, 2))
    ax.set_zticks(np.arange(-10, 11, 2))
    
    ax.xaxis.set_tick_params(labelsize=10)
    ax.yaxis.set_tick_params(labelsize=10)
    ax.zaxis.set_tick_params(labelsize=10)
    
    # Координатные оси
    ax.xaxis.pane.set_edgecolor('gray')
    ax.yaxis.pane.set_edgecolor('gray')
    ax.zaxis.pane.set_edgecolor('gray')
    ax.xaxis.pane.set_alpha(0.1)
    ax.yaxis.pane.set_alpha(0.1)
    ax.zaxis.pane.set_alpha(0.1)
    
    # Стрелки осей
    axis_length = 8.0
    ax.quiver(0, 0, 0, axis_length, 0, 0, color='r', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='X')
    ax.quiver(0, 0, 0, 0, axis_length, 0, color='g', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='Y')
    ax.quiver(0, 0, 0, 0, 0, axis_length, color='b', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='Z')
    
    ax.view_init(elev=25, azim=45)
    ax.legend(loc='upper right', fontsize=10)
    
    plt.tight_layout()
    plt.show()

def confirm_func_lsystem():
    try:
        depth = int(depth_entry_lsystem.get())
        if depth < 1:
            depth = 1
        elif depth > 5:
            depth = 5
            print("Внимание: глубина ограничена 5 для производительности")
            
        length = float(length_entry_lsystem.get())
        if length <= 0:
            length = 1.5
            
        draw_3d_ice_fractal_lsystem(depth, length)
    except ValueError:
        print("Пожалуйста, введите корректные числа")

   
if __name__ == "__main__":

    root = tk.Tk()    

   
    depth_label = tk.Label(root, text="Глубина фрактала:", 
                          font=('Arial', 10), bg='#f0f8ff', fg='#34495e')
    depth_label.grid(row=1, column=0, padx=10, pady=10, sticky='w')
    depth_entry_lsystem = tk.Entry(root, font=('Arial', 10), width=15)
    depth_entry_lsystem.insert(0, "3")
    depth_entry_lsystem.grid(row=1, column=1, padx=10, pady=10)
    
    length_label = tk.Label(root, text="Масштаб фрактала:", 
                           font=('Arial', 10), bg='#f0f8ff', fg='#34495e')
    length_label.grid(row=2, column=0, padx=10, pady=10, sticky='w')
    length_entry_lsystem = tk.Entry(root, font=('Arial', 10), width=15)
    length_entry_lsystem.insert(0, "1.5")
    length_entry_lsystem.grid(row=2, column=1, padx=10, pady=10)
    
    confirm_button = tk.Button(root, text="Создать фрактал", 
                              command=confirm_func_lsystem, 
                              font=('Arial', 11, 'bold'),
                              bg='#3498db', fg='white',
                              activebackground='#2980b9',
                              relief='raised', padx=20, pady=10)
    confirm_button.grid(row=3, column=0, columnspan=2, pady=30)

    root.mainloop()