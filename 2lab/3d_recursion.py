import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk

def draw_ice_fractal_snowflake(depth, total_length=16.0):
    fig = plt.figure(figsize=(14, 12))
    ax = fig.add_subplot(111, projection='3d')
    ax.set_title(f"3D Снежинка из ледяного фрактала (глубина: {depth})", fontsize=16, fontweight='bold')
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_zlabel('Z', fontsize=12)
    
    lines = []
    
    def rotate_2d(v, angle_degrees):
        """Поворот 2D вектора (только X, Y)"""
        angle = np.radians(angle_degrees)
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        x, y = v[0], v[1]
        return np.array([x * cos_a - y * sin_a, x * sin_a + y * cos_a, v[2]])
    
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
    
    def rotate_3d_z(points, angle_degrees):
        """Поворот вокруг оси Z"""
        angle = np.radians(angle_degrees)
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        rotated = points.copy()
        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]
            rotated[i][0] = x * cos_a - y * sin_a
            rotated[i][1] = x * sin_a + y * cos_a
        return rotated
    
    def mirror_3d(points, axis='x'):
        """Зеркальное отражение относительно плоскости"""
        mirrored = points.copy()
        if axis == 'x':
            mirrored[:, 0] = -mirrored[:, 0]  # Отражение по X
        elif axis == 'y':
            mirrored[:, 1] = -mirrored[:, 1]  # Отражение по Y
        elif axis == 'z':
            mirrored[:, 2] = -mirrored[:, 2]  # Отражение по Z
        elif axis == 'xy':
            mirrored[:, 0] = -mirrored[:, 0]  # Отражение по X и Y
            mirrored[:, 1] = -mirrored[:, 1]
        return mirrored
    
    def draw_recursive(current_point, current_dir, current_depth, length):
        """Рисует плоский фрактал (без Z-вариаций)"""
        if current_depth == 0:
            end_point = current_point + current_dir * length
            # Сохраняем линию с Z=0
            lines.append([current_point.copy(), end_point.copy()])
            return end_point
        
        # 1. Первый сегмент (половина длины)
        end1 = draw_recursive(
            current_point, 
            current_dir, 
            current_depth - 1, 
            length / 2
        )
        
        # 2. Поворот на 120 градусов
        dir2 = rotate_2d(current_dir, 120)
        end2 = draw_recursive(
            end1, 
            dir2, 
            current_depth - 1, 
            length / 4
        )
        
        # 3. Поворот на 180 градусов
        dir3 = rotate_2d(dir2, -180)
        end3 = draw_recursive(
            end2, 
            dir3, 
            current_depth - 1, 
            length / 4
        )
        
        # 4. Поворот на 120 градусов
        dir4 = rotate_2d(dir3, 120)
        end4 = draw_recursive(
            end3, 
            dir4, 
            current_depth - 1, 
            length / 4
        )
        
        # 5. Поворот на 180 градусов
        dir5 = rotate_2d(dir4, -180)
        end5 = draw_recursive(
            end4, 
            dir5, 
            current_depth - 1, 
            length / 4
        )
        
        # 6. Поворот на 120 градусов
        dir6 = rotate_2d(dir5, 120)
        end6 = draw_recursive(
            end5, 
            dir6, 
            current_depth - 1, 
            length / 2
        )
        
        return end6
    
    # Рисуем исходный плоский фрактал в плоскости XY
    # Масштабируем начальную точку, чтобы снежинка занимала больше пространства
    scale_factor = 8.0  # Увеличиваем начальный размер
    start_point = np.array([-total_length/2 * scale_factor, 0.0, 0.0])
    direction = np.array([1.0, 0.0, 0.0])
    
    # Очищаем линии
    lines = []
    
    draw_recursive(start_point, direction, depth, total_length * scale_factor)
    
    # Конвертируем линии в numpy массив для вращения
    original_lines = []
    for line in lines:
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
    
    # === 1. ОСНОВНАЯ ЧАСТЬ СНЕЖИНКИ ===
    
    # 1.1 Исходный фрактал (плоский)
    for line_points in original_lines:
        all_lines_to_draw.append((line_points, 'main'))
    
    # 1.2 Копии с вращением вокруг оси X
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
    
    # 1.3 Добавляем вращения вокруг оси Y для объема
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
    
    # === 2. ОТРАЖЕННЫЕ ЧАСТИ ДЛЯ ПОЛНОЙ СНЕЖИНКИ ===
    # Зеркально отражаем все линии относительно разных плоскостей
    
    # 2.1 Отражение относительно плоскости YZ (зеркало по оси X)
    mirrored_lines_x = []
    for line_points, _ in all_lines_to_draw[:len(original_lines)*(copies*2+1)]:  # Берем только основные части
        mirrored_line = mirror_3d(line_points, axis='x')
        mirrored_lines_x.append((mirrored_line, 'mirror_x'))
    
    all_lines_to_draw.extend(mirrored_lines_x)
    
    # 2.2 Отражение относительно плоскости XZ (зеркало по оси Y)
    mirrored_lines_y = []
    for line_points, _ in all_lines_to_draw[:len(original_lines)*(copies*2+1)]:  # Берем только основные части
        mirrored_line = mirror_3d(line_points, axis='y')
        mirrored_lines_y.append((mirrored_line, 'mirror_y'))
    
    all_lines_to_draw.extend(mirrored_lines_y)
    
    # 2.3 Отражение относительно плоскости XY (зеркало по оси Z) - создаем нижнюю часть
    mirrored_lines_z = []
    for line_points, part_type in all_lines_to_draw:
        if part_type in ['main', 'mirror_x', 'mirror_y']:  # Отражаем все верхние части
            mirrored_line = mirror_3d(line_points, axis='z')
            mirrored_lines_z.append((mirrored_line, 'mirror_z'))
    
    all_lines_to_draw.extend(mirrored_lines_z)
    
    # 2.4 Диагональные отражения для полной симметрии (опционально, для глубины >= 3)
    if depth >= 3:
        # Отражение по обеим осям X и Y одновременно
        mirrored_lines_xy = []
        for line_points, part_type in all_lines_to_draw[:len(original_lines)*(copies*2+1)]:
            if part_type == 'main':
                mirrored_line = mirror_3d(line_points, axis='xy')
                mirrored_lines_xy.append((mirrored_line, 'mirror_xy'))
        
        all_lines_to_draw.extend(mirrored_lines_xy)
        
        # И отражаем эти диагональные части по Z
        mirrored_lines_xy_z = []
        for line_points, _ in mirrored_lines_xy:
            mirrored_line = mirror_3d(line_points, axis='z')
            mirrored_lines_xy_z.append((mirrored_line, 'mirror_xy_z'))
        
        all_lines_to_draw.extend(mirrored_lines_xy_z)
    
    # === 3. ЦЕНТРАЛЬНОЕ ЯДРО СНЕЖИНКИ ===
    # Добавляем маленькие вращающиеся элементы в центре для завершенности
    if depth >= 2:
        center_lines = []
        center_size = 2.0  # Фиксированный размер центра
        
        # Создаем маленький крест в центре
        for angle in [0, 90, 180, 270]:
            start_center = np.array([0, 0, 0])
            dir_center = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle)), 0])
            end_center = start_center + dir_center * center_size
            
            center_line = np.array([start_center, end_center])
            
            # Несколько слоев с небольшим поворотом по Z
            for z_angle in [0, 30, 60]:
                rotated_center = rotate_3d_z(center_line, z_angle)
                center_lines.append((rotated_center, 'center'))
        
        all_lines_to_draw.extend(center_lines)
    
    # === 4. ОТРИСОВКА ВСЕХ ЛИНИЙ ===
    # ЕДИНЫЙ ЦВЕТ ДЛЯ ВСЕХ ЛИНИЙ
    line_color = (0.2, 0.5, 0.9, 0.8)  # Красивый синий цвет
    
    for line_points, part_type in all_lines_to_draw:
        # Одинаковая толщина для всех линий
        if part_type == 'center':
            linewidth = 1.8
            alpha = 0.9
        else:
            linewidth = 2.0 - depth * 0.1
            if linewidth < 0.8:
                linewidth = 0.8
            alpha = 0.7
        
        # Рисуем линию
        ax.plot(
            line_points[:, 0], 
            line_points[:, 1], 
            line_points[:, 2], 
            color=line_color, 
            linewidth=linewidth,
            alpha=alpha,
            solid_capstyle='round'
        )
    
    # === 5. НАСТРОЙКА ОТОБРАЖЕНИЯ ===
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # ФИКСИРОВАННЫЙ МАСШТАБ: от -10 до 10 по всем осям
    fixed_limit = 10.0
    
    # Устанавливаем фиксированный масштаб по осям
    ax.set_xlim([-fixed_limit, fixed_limit])
    ax.set_ylim([-fixed_limit, fixed_limit])
    ax.set_zlim([-fixed_limit, fixed_limit])
    
    # ВОССТАНАВЛИВАЕМ РАЗМЕТКУ ОСЕЙ
    ax.set_xticks(np.arange(-10, 11, 2))
    ax.set_yticks(np.arange(-10, 11, 2))
    ax.set_zticks(np.arange(-10, 11, 2))
    
    # Делаем подписи осей более читаемыми
    ax.xaxis.set_tick_params(labelsize=10)
    ax.yaxis.set_tick_params(labelsize=10)
    ax.zaxis.set_tick_params(labelsize=10)
    
    # Настраиваем цвет осей
    ax.xaxis.pane.set_edgecolor('gray')
    ax.yaxis.pane.set_edgecolor('gray')
    ax.zaxis.pane.set_edgecolor('gray')
    
    # Делаем плоскости слегка прозрачными
    ax.xaxis.pane.set_alpha(0.1)
    ax.yaxis.pane.set_alpha(0.1)
    ax.zaxis.pane.set_alpha(0.1)
    
    # Добавляем координатные оси в центре
    axis_length = 8.0  # Длина стрелок осей
    ax.quiver(0, 0, 0, axis_length, 0, 0, color='r', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='X')
    ax.quiver(0, 0, 0, 0, axis_length, 0, color='g', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='Y')
    ax.quiver(0, 0, 0, 0, 0, axis_length, color='b', arrow_length_ratio=0.1, linewidth=1.5, alpha=0.7, label='Z')
    
    # Настраиваем вид для лучшего отображения снежинки
    ax.view_init(elev=25, azim=45)
    
    # Включаем легенду для осей
    ax.legend(loc='upper right', fontsize=10)
    
    plt.tight_layout()
    plt.show()

def confirm_func():
    try:
        depth = int(depth_entry.get())
        if depth < 1:
            depth = 1
        elif depth > 5:
            depth = 5
            print("Внимание: глубина ограничена 5 для производительности")

        length = float(lenght_entry.get())
        if length <= 0:
            length = 1.5
            
        draw_ice_fractal_snowflake(depth, length)
    except ValueError:
        print("Пожалуйста, введите корректные числа")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Генератор 3D снежинки")
    
    root.configure(bg='#f0f8ff')
    
    depth_label = tk.Label(root, text="Глубина фрактала :", 
                          font=('Arial', 10), bg='#f0f8ff', fg='#34495e')
    depth_label.grid(row=1, column=0, padx=10, pady=10, sticky='w')
    depth_entry = tk.Entry(root, font=('Arial', 10), width=15)
    depth_entry.grid(row=1, column=1, padx=10, pady=10)
    
    lenght_label = tk.Label(root, text="Масштаб фрактала :", 
                           font=('Arial', 10), bg='#f0f8ff', fg='#34495e')
    lenght_label.grid(row=2, column=0, padx=10, pady=10, sticky='w')
    lenght_entry = tk.Entry(root, font=('Arial', 10), width=15)
    lenght_entry.grid(row=2, column=1, padx=10, pady=10)
    
    confirm_button = tk.Button(root, text="Создать", 
                              command=confirm_func, 
                              font=('Arial', 11, 'bold'),
                              bg='#3498db', fg='white',
                              activebackground='#2980b9',
                              relief='raised', padx=20, pady=10)
    confirm_button.grid(row=3, column=0, columnspan=2, pady=30)
    
    root.mainloop()