from ZaharPythonLearn.Game.service.text import Text

class Score(Text):
    def __init__(self, position, font_size, color, score=0, record=0):
        text = f"Score: {score}/{record}"
        super().__init__(position, font_size, text, color)
        self.score = score
        self.record = record

    def set_score(self, score):
        self.score = score
        self.text = f"Score: {score}/{self.record}"
        self.text_surface = self.font.render(self.text, True, (self.color.r, self.color.g, self.color.b))
