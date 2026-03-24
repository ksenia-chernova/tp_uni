import pygame

TILE_WIDTH = 30

class CompositeRect:
    def __init__(self, *rects, border_color=(255, 0, 0), fill_color=(255, 200, 200)):
        self.rects = list(rects)
        self.border_color = border_color
        self.fill_color = fill_color
        self.border_width = 3
    
    def draw(self, surface):
        for rect in self.rects:
            pygame.draw.rect(surface, self.fill_color, rect)
            pygame.draw.rect(surface, self.border_color, rect, self.border_width)
    
    def move(self, dx, dy):
        for rect in self.rects:
            rect.x += dx
            rect.y += dy
    
    def contains(self, point):
        return any(rect.collidepoint(point) for rect in self.rects)
    
    def get_bounding_rect(self):
        return self.rects[0].unionall(self.rects[1:])

#1
rect1_1 = pygame.Rect(10, 170, TILE_WIDTH, TILE_WIDTH)
figure1 = CompositeRect(rect1_1, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#2
rect1_2 = pygame.Rect(60, 170, TILE_WIDTH, TILE_WIDTH)
rect2_2 = pygame.Rect(87, 170, TILE_WIDTH, TILE_WIDTH)
figure2 = CompositeRect(rect1_2, rect2_2, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#3
rect1_3 = pygame.Rect(137, 170, TILE_WIDTH, TILE_WIDTH)
rect2_3 = pygame.Rect(164, 170, TILE_WIDTH, TILE_WIDTH)
rect3_3 = pygame.Rect(164, 143, TILE_WIDTH, TILE_WIDTH)
figure3 = CompositeRect(rect1_3, rect2_3, rect3_3, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#4
rect1_4 = pygame.Rect(214, 170, TILE_WIDTH, TILE_WIDTH)
rect2_4 = pygame.Rect(241, 170, TILE_WIDTH, TILE_WIDTH)
rect3_4 = pygame.Rect(268, 170, TILE_WIDTH, TILE_WIDTH)
figure4 = CompositeRect(rect1_4, rect2_4, rect3_4, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#5
rect1_5 = pygame.Rect(328, 170, TILE_WIDTH, TILE_WIDTH)
rect2_5 = pygame.Rect(355, 170, TILE_WIDTH, TILE_WIDTH)
rect3_5 = pygame.Rect(328, 143, TILE_WIDTH, TILE_WIDTH)
rect4_5 = pygame.Rect(355, 143, TILE_WIDTH, TILE_WIDTH)
figure5 = CompositeRect(rect1_5, rect2_5, rect3_5, rect4_5, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#6
rect1_6 = pygame.Rect(10, 247, TILE_WIDTH, TILE_WIDTH)
rect2_6 = pygame.Rect(37, 247, TILE_WIDTH, TILE_WIDTH)
rect3_6 = pygame.Rect(64, 247, TILE_WIDTH, TILE_WIDTH)
rect4_6 = pygame.Rect(37, 220, TILE_WIDTH, TILE_WIDTH)
figure6 = CompositeRect(rect1_6, rect2_6, rect3_6, rect4_6, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#7
rect1_7 = pygame.Rect(124, 247, TILE_WIDTH, TILE_WIDTH)
rect2_7 = pygame.Rect(151, 247, TILE_WIDTH, TILE_WIDTH)
rect3_7 = pygame.Rect(178, 247, TILE_WIDTH, TILE_WIDTH)
rect4_7 = pygame.Rect(205, 247, TILE_WIDTH, TILE_WIDTH)
figure7 = CompositeRect(rect1_7, rect2_7, rect3_7, rect4_7, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#8
rect1_8 = pygame.Rect(265, 247, TILE_WIDTH, TILE_WIDTH)
rect2_8 = pygame.Rect(292, 247, TILE_WIDTH, TILE_WIDTH)
rect3_8 = pygame.Rect(319, 247, TILE_WIDTH, TILE_WIDTH)
rect4_8 = pygame.Rect(319, 220, TILE_WIDTH, TILE_WIDTH)
figure8 = CompositeRect(rect1_8, rect2_8, rect3_8, rect4_8, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#9
rect1_9 = pygame.Rect(10, 324, TILE_WIDTH, TILE_WIDTH)
rect2_9 = pygame.Rect(37, 324, TILE_WIDTH, TILE_WIDTH)
rect3_9 = pygame.Rect(37, 297, TILE_WIDTH, TILE_WIDTH)
rect4_9 = pygame.Rect(64, 297, TILE_WIDTH, TILE_WIDTH)
figure9 = CompositeRect(rect1_9, rect2_9, rect3_9, rect4_9, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#10
rect1_10 = pygame.Rect(124, 324, TILE_WIDTH, TILE_WIDTH)
rect2_10 = pygame.Rect(151, 324, TILE_WIDTH, TILE_WIDTH)
rect3_10 = pygame.Rect(178, 324, TILE_WIDTH, TILE_WIDTH)
rect4_10 = pygame.Rect(205, 324, TILE_WIDTH, TILE_WIDTH)
rect5_10 = pygame.Rect(124, 297, TILE_WIDTH, TILE_WIDTH)
figure10 = CompositeRect(rect1_10, rect2_10, rect3_10, rect4_10, rect5_10, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#11
rect1_11 = pygame.Rect(265, 351, TILE_WIDTH, TILE_WIDTH)
rect2_11 = pygame.Rect(292, 351, TILE_WIDTH, TILE_WIDTH)
rect3_11 = pygame.Rect(319, 351, TILE_WIDTH, TILE_WIDTH)
rect4_11 = pygame.Rect(292, 324, TILE_WIDTH, TILE_WIDTH)
rect5_11 = pygame.Rect(292, 297, TILE_WIDTH, TILE_WIDTH)
figure11 = CompositeRect(rect1_11, rect2_11, rect3_11, rect4_11, rect5_11, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#12
rect1_12 = pygame.Rect(10, 379, TILE_WIDTH, TILE_WIDTH)
rect2_12 = pygame.Rect(10, 406, TILE_WIDTH, TILE_WIDTH)
rect3_12 = pygame.Rect(10, 433, TILE_WIDTH, TILE_WIDTH)
rect4_12 = pygame.Rect(37, 433, TILE_WIDTH, TILE_WIDTH)
rect5_12 = pygame.Rect(64, 433, TILE_WIDTH, TILE_WIDTH)
figure12 = CompositeRect(rect1_12, rect2_12, rect3_12, rect4_12, rect5_12, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#13
rect1_13 = pygame.Rect(124, 433, TILE_WIDTH, TILE_WIDTH)
rect2_13 = pygame.Rect(151, 433, TILE_WIDTH, TILE_WIDTH)
rect3_13 = pygame.Rect(151, 406, TILE_WIDTH, TILE_WIDTH)
rect4_13 = pygame.Rect(178, 406, TILE_WIDTH, TILE_WIDTH)
rect5_13 = pygame.Rect(205, 406, TILE_WIDTH, TILE_WIDTH)
figure13 = CompositeRect(rect1_13, rect2_13, rect3_13, rect4_13, rect5_13, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#14
rect1_14 = pygame.Rect(10, 547, TILE_WIDTH, TILE_WIDTH)
rect2_14 = pygame.Rect(10, 520, TILE_WIDTH, TILE_WIDTH)
rect3_14 = pygame.Rect(37, 520, TILE_WIDTH, TILE_WIDTH)
rect4_14 = pygame.Rect(64, 520, TILE_WIDTH, TILE_WIDTH)
rect5_14 = pygame.Rect(64, 493, TILE_WIDTH, TILE_WIDTH)
figure14 = CompositeRect(rect1_14, rect2_14, rect3_14, rect4_14, rect5_14, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#15
rect1_15 = pygame.Rect(10, 607, TILE_WIDTH, TILE_WIDTH)
rect2_15 = pygame.Rect(10, 634, TILE_WIDTH, TILE_WIDTH)
rect3_15 = pygame.Rect(10, 661, TILE_WIDTH, TILE_WIDTH)
rect4_15 = pygame.Rect(10, 688, TILE_WIDTH, TILE_WIDTH)
rect5_15 = pygame.Rect(10, 715, TILE_WIDTH, TILE_WIDTH)
figure15 = CompositeRect(rect1_15, rect2_15, rect3_15, rect4_15, rect5_15, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#16
rect1_16 = pygame.Rect(124, 493, TILE_WIDTH, TILE_WIDTH)
rect2_16 = pygame.Rect(124, 520, TILE_WIDTH, TILE_WIDTH)
rect3_16 = pygame.Rect(151, 520, TILE_WIDTH, TILE_WIDTH)
rect4_16 = pygame.Rect(124, 547, TILE_WIDTH, TILE_WIDTH)
rect5_16 = pygame.Rect(151, 547, TILE_WIDTH, TILE_WIDTH)
figure16 = CompositeRect(rect1_16, rect2_16, rect3_16, rect4_16, rect5_16, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#17
rect1_17 = pygame.Rect(211, 547, TILE_WIDTH, TILE_WIDTH)
rect2_17 = pygame.Rect(211, 520, TILE_WIDTH, TILE_WIDTH)
rect3_17 = pygame.Rect(238, 520, TILE_WIDTH, TILE_WIDTH)
rect4_17 = pygame.Rect(238, 493, TILE_WIDTH, TILE_WIDTH)
rect5_17 = pygame.Rect(265, 493, TILE_WIDTH, TILE_WIDTH)
figure17 = CompositeRect(rect1_17, rect2_17, rect3_17, rect4_17, rect5_17, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#18
rect1_18 = pygame.Rect(325, 547, TILE_WIDTH, TILE_WIDTH)
rect2_18 = pygame.Rect(352, 547, TILE_WIDTH, TILE_WIDTH)
rect3_18 = pygame.Rect(325, 520, TILE_WIDTH, TILE_WIDTH)
rect4_18 = pygame.Rect(325, 493, TILE_WIDTH, TILE_WIDTH)
rect5_18 = pygame.Rect(352, 493, TILE_WIDTH, TILE_WIDTH)
figure18 = CompositeRect(rect1_18, rect2_18, rect3_18, rect4_18, rect5_18, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#19
rect1_19 = pygame.Rect(70, 634, TILE_WIDTH, TILE_WIDTH)
rect2_19 = pygame.Rect(97, 607, TILE_WIDTH, TILE_WIDTH)
rect3_19 = pygame.Rect(97, 634, TILE_WIDTH, TILE_WIDTH)
rect4_19 = pygame.Rect(97, 661, TILE_WIDTH, TILE_WIDTH)
rect5_19 = pygame.Rect(124, 607, TILE_WIDTH, TILE_WIDTH)
figure19 = CompositeRect(rect1_19, rect2_19, rect3_19, rect4_19, rect5_19, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#20
rect1_20 = pygame.Rect(184, 634, TILE_WIDTH, TILE_WIDTH)
rect2_20 = pygame.Rect(211, 607, TILE_WIDTH, TILE_WIDTH)
rect3_20 = pygame.Rect(211, 634, TILE_WIDTH, TILE_WIDTH)
rect4_20 = pygame.Rect(211, 661, TILE_WIDTH, TILE_WIDTH)
rect5_20 = pygame.Rect(238, 634, TILE_WIDTH, TILE_WIDTH)
figure20 = CompositeRect(rect1_20, rect2_20, rect3_20, rect4_20, rect5_20, border_color=(255, 0, 0), fill_color=(255, 200, 200))

#21
rect1_21 = pygame.Rect(298, 634, TILE_WIDTH, TILE_WIDTH)
rect2_21 = pygame.Rect(325, 634, TILE_WIDTH, TILE_WIDTH)
rect3_21 = pygame.Rect(325, 661, TILE_WIDTH, TILE_WIDTH)
rect4_21 = pygame.Rect(352, 634, TILE_WIDTH, TILE_WIDTH)
rect5_21 = pygame.Rect(379, 634, TILE_WIDTH, TILE_WIDTH)
figure21 = CompositeRect(rect1_21, rect2_21, rect3_21, rect4_21, rect5_21, border_color=(255, 0, 0), fill_color=(255, 200, 200))

# Второй набор фигур (синяя граница, светло-синяя заливка)
#1
rect1_1_blue = pygame.Rect(10 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
figure1_blue = CompositeRect(rect1_1_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#2
rect1_2_blue = pygame.Rect(60 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect2_2_blue = pygame.Rect(87 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
figure2_blue = CompositeRect(rect1_2_blue, rect2_2_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#3
rect1_3_blue = pygame.Rect(137 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect2_3_blue = pygame.Rect(164 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect3_3_blue = pygame.Rect(164 + 1100, 143, TILE_WIDTH, TILE_WIDTH)
figure3_blue = CompositeRect(rect1_3_blue, rect2_3_blue, rect3_3_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#4
rect1_4_blue = pygame.Rect(214 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect2_4_blue = pygame.Rect(241 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect3_4_blue = pygame.Rect(268 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
figure4_blue = CompositeRect(rect1_4_blue, rect2_4_blue, rect3_4_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#5
rect1_5_blue = pygame.Rect(328 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect2_5_blue = pygame.Rect(355 + 1100, 170, TILE_WIDTH, TILE_WIDTH)
rect3_5_blue = pygame.Rect(328 + 1100, 143, TILE_WIDTH, TILE_WIDTH)
rect4_5_blue = pygame.Rect(355 + 1100, 143, TILE_WIDTH, TILE_WIDTH)
figure5_blue = CompositeRect(rect1_5_blue, rect2_5_blue, rect3_5_blue, rect4_5_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#6
rect1_6_blue = pygame.Rect(10 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect2_6_blue = pygame.Rect(37 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect3_6_blue = pygame.Rect(64 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect4_6_blue = pygame.Rect(37 + 1100, 220, TILE_WIDTH, TILE_WIDTH)
figure6_blue = CompositeRect(rect1_6_blue, rect2_6_blue, rect3_6_blue, rect4_6_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#7
rect1_7_blue = pygame.Rect(124 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect2_7_blue = pygame.Rect(151 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect3_7_blue = pygame.Rect(178 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect4_7_blue = pygame.Rect(205 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
figure7_blue = CompositeRect(rect1_7_blue, rect2_7_blue, rect3_7_blue, rect4_7_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#8
rect1_8_blue = pygame.Rect(265 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect2_8_blue = pygame.Rect(292 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect3_8_blue = pygame.Rect(319 + 1100, 247, TILE_WIDTH, TILE_WIDTH)
rect4_8_blue = pygame.Rect(319 + 1100, 220, TILE_WIDTH, TILE_WIDTH)
figure8_blue = CompositeRect(rect1_8_blue, rect2_8_blue, rect3_8_blue, rect4_8_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#9
rect1_9_blue = pygame.Rect(10 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect2_9_blue = pygame.Rect(37 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect3_9_blue = pygame.Rect(37 + 1100, 297, TILE_WIDTH, TILE_WIDTH)
rect4_9_blue = pygame.Rect(64 + 1100, 297, TILE_WIDTH, TILE_WIDTH)
figure9_blue = CompositeRect(rect1_9_blue, rect2_9_blue, rect3_9_blue, rect4_9_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#10
rect1_10_blue = pygame.Rect(124 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect2_10_blue = pygame.Rect(151 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect3_10_blue = pygame.Rect(178 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect4_10_blue = pygame.Rect(205 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect5_10_blue = pygame.Rect(124 + 1100, 297, TILE_WIDTH, TILE_WIDTH)
figure10_blue = CompositeRect(rect1_10_blue, rect2_10_blue, rect3_10_blue, rect4_10_blue, rect5_10_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#11
rect1_11_blue = pygame.Rect(265 + 1100, 351, TILE_WIDTH, TILE_WIDTH)
rect2_11_blue = pygame.Rect(292 + 1100, 351, TILE_WIDTH, TILE_WIDTH)
rect3_11_blue = pygame.Rect(319 + 1100, 351, TILE_WIDTH, TILE_WIDTH)
rect4_11_blue = pygame.Rect(292 + 1100, 324, TILE_WIDTH, TILE_WIDTH)
rect5_11_blue = pygame.Rect(292 + 1100, 297, TILE_WIDTH, TILE_WIDTH)
figure11_blue = CompositeRect(rect1_11_blue, rect2_11_blue, rect3_11_blue, rect4_11_blue, rect5_11_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#12
rect1_12_blue = pygame.Rect(10 + 1100, 379, TILE_WIDTH, TILE_WIDTH)
rect2_12_blue = pygame.Rect(10 + 1100, 406, TILE_WIDTH, TILE_WIDTH)
rect3_12_blue = pygame.Rect(10 + 1100, 433, TILE_WIDTH, TILE_WIDTH)
rect4_12_blue = pygame.Rect(37 + 1100, 433, TILE_WIDTH, TILE_WIDTH)
rect5_12_blue = pygame.Rect(64 + 1100, 433, TILE_WIDTH, TILE_WIDTH)
figure12_blue = CompositeRect(rect1_12_blue, rect2_12_blue, rect3_12_blue, rect4_12_blue, rect5_12_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#13
rect1_13_blue = pygame.Rect(124 + 1100, 433, TILE_WIDTH, TILE_WIDTH)
rect2_13_blue = pygame.Rect(151 + 1100, 433, TILE_WIDTH, TILE_WIDTH)
rect3_13_blue = pygame.Rect(151 + 1100, 406, TILE_WIDTH, TILE_WIDTH)
rect4_13_blue = pygame.Rect(178 + 1100, 406, TILE_WIDTH, TILE_WIDTH)
rect5_13_blue = pygame.Rect(205 + 1100, 406, TILE_WIDTH, TILE_WIDTH)
figure13_blue = CompositeRect(rect1_13_blue, rect2_13_blue, rect3_13_blue, rect4_13_blue, rect5_13_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#14
rect1_14_blue = pygame.Rect(10 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
rect2_14_blue = pygame.Rect(10 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect3_14_blue = pygame.Rect(37 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect4_14_blue = pygame.Rect(64 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect5_14_blue = pygame.Rect(64 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
figure14_blue = CompositeRect(rect1_14_blue, rect2_14_blue, rect3_14_blue, rect4_14_blue, rect5_14_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#15
rect1_15_blue = pygame.Rect(10 + 1100, 607, TILE_WIDTH, TILE_WIDTH)
rect2_15_blue = pygame.Rect(10 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect3_15_blue = pygame.Rect(10 + 1100, 661, TILE_WIDTH, TILE_WIDTH)
rect4_15_blue = pygame.Rect(10 + 1100, 688, TILE_WIDTH, TILE_WIDTH)
rect5_15_blue = pygame.Rect(10 + 1100, 715, TILE_WIDTH, TILE_WIDTH)
figure15_blue = CompositeRect(rect1_15_blue, rect2_15_blue, rect3_15_blue, rect4_15_blue, rect5_15_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#16
rect1_16_blue = pygame.Rect(124 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
rect2_16_blue = pygame.Rect(124 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect3_16_blue = pygame.Rect(151 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect4_16_blue = pygame.Rect(124 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
rect5_16_blue = pygame.Rect(151 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
figure16_blue = CompositeRect(rect1_16_blue, rect2_16_blue, rect3_16_blue, rect4_16_blue, rect5_16_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#17
rect1_17_blue = pygame.Rect(211 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
rect2_17_blue = pygame.Rect(211 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect3_17_blue = pygame.Rect(238 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect4_17_blue = pygame.Rect(238 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
rect5_17_blue = pygame.Rect(265 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
figure17_blue = CompositeRect(rect1_17_blue, rect2_17_blue, rect3_17_blue, rect4_17_blue, rect5_17_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#18
rect1_18_blue = pygame.Rect(325 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
rect2_18_blue = pygame.Rect(352 + 1100, 547, TILE_WIDTH, TILE_WIDTH)
rect3_18_blue = pygame.Rect(325 + 1100, 520, TILE_WIDTH, TILE_WIDTH)
rect4_18_blue = pygame.Rect(325 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
rect5_18_blue = pygame.Rect(352 + 1100, 493, TILE_WIDTH, TILE_WIDTH)
figure18_blue = CompositeRect(rect1_18_blue, rect2_18_blue, rect3_18_blue, rect4_18_blue, rect5_18_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#19
rect1_19_blue = pygame.Rect(70 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect2_19_blue = pygame.Rect(97 + 1100, 607, TILE_WIDTH, TILE_WIDTH)
rect3_19_blue = pygame.Rect(97 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect4_19_blue = pygame.Rect(97 + 1100, 661, TILE_WIDTH, TILE_WIDTH)
rect5_19_blue = pygame.Rect(124 + 1100, 607, TILE_WIDTH, TILE_WIDTH)
figure19_blue = CompositeRect(rect1_19_blue, rect2_19_blue, rect3_19_blue, rect4_19_blue, rect5_19_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#20
rect1_20_blue = pygame.Rect(184 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect2_20_blue = pygame.Rect(211 + 1100, 607, TILE_WIDTH, TILE_WIDTH)
rect3_20_blue = pygame.Rect(211 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect4_20_blue = pygame.Rect(211 + 1100, 661, TILE_WIDTH, TILE_WIDTH)
rect5_20_blue = pygame.Rect(238 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
figure20_blue = CompositeRect(rect1_20_blue, rect2_20_blue, rect3_20_blue, rect4_20_blue, rect5_20_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

#21
rect1_21_blue = pygame.Rect(298 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect2_21_blue = pygame.Rect(325 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect3_21_blue = pygame.Rect(325 + 1100, 661, TILE_WIDTH, TILE_WIDTH)
rect4_21_blue = pygame.Rect(352 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
rect5_21_blue = pygame.Rect(379 + 1100, 634, TILE_WIDTH, TILE_WIDTH)
figure21_blue = CompositeRect(rect1_21_blue, rect2_21_blue, rect3_21_blue, rect4_21_blue, rect5_21_blue, border_color=(0, 0, 255), fill_color=(200, 200, 255))

red_figures = [figure1, figure2, figure3, figure4, figure5, figure6, figure7, figure8, figure9, figure10,
               figure11, figure12, figure13, figure14, figure15, figure16, figure17, figure18, figure19,
               figure20, figure21]

blue_figures = [figure1_blue, figure2_blue, figure3_blue, figure4_blue, figure5_blue, figure6_blue, figure7_blue,
                figure8_blue, figure9_blue, figure10_blue, figure11_blue, figure12_blue, figure13_blue, figure14_blue,
                figure15_blue, figure16_blue, figure17_blue, figure18_blue, figure19_blue, figure20_blue, figure21_blue]

all_figures = red_figures + blue_figures

