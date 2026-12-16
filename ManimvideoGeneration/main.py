from manim import *

class HelloWorld(Scene):
    def construct(self):
        text = Text("Hello , Ujjwal ! \n---Krish---")
        self.play(Write(text))
        self.wait(2)