import pygame
from ZaharPythonLearn.Game.service import Vector2, Color, GameVars

class Button:
    def __init__(self, position: Vector2, size: Vector2, text: str, color: Color, text_color: Color):
        GameVars.objects_pool.append(self)
        GameVars.event_objects.append(self)
        self.rect = pygame.Rect(position.x, position.y, size.x, size.y)
        self.position = position
        self.size = size
        self.text = text
        self.color = color
        self.text_color = text_color

        self.font = pygame.font.SysFont(None, 36)

        self.text_surf = self.font.render(self.text, True, (self.text_color.r, self.text_color.g, self.text_color.b))
        self.text_rect = self.text_surf.get_rect(center=self.rect.center)

        self.is_hovered = False
        self.on_click_func = lambda: None

    def render(self, surface):
        pygame.draw.rect(surface, (self.color.r, self.color.g, self.color.b), self.rect, border_radius=8)
        surface.blit(self.text_surf, self.text_rect)

    def update(self, delta_time):
        pass

    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered:
                self.on_click_func()
                return True
        return False

    def on_click(self, on_click_func):
        self.on_click_func = on_click_func
