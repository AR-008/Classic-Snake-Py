from turtle import Turtle
ALIGN='center'
FONT=("Courier",20,"normal")
class Score(Turtle):
    relative_path="./day20/data.txt"
    file_path="/Users/ARUN/OneDrive/Desktop/python-files/100 days of programe/day20/data.txt"
    with open(file_path,"r") as file:
        hs=int(file.read())
    def __init__(self) -> None:

        super().__init__()
        self.score_count=0
        self.high_score=Score.hs
        #another option for diong this
        # with open(Score.file_path,"r") as file:
        #     self.high_score=int(file.read())
        self.penup()
        self.hideturtle()
        self.color("green")
        
    def score_board(self):
        
        self.goto(-10,350)
        self.clear()
        self.write(f"Current score = {self.score_count}  High Score = {self.high_score}",align=ALIGN,font=FONT)
        
    def reset_score(self):

        if self.score_count>self.high_score:
            self.high_score=self.score_count

        str_of_highScore=str(self.high_score)

        with open(Score.file_path,"w") as file:
            file.write(str_of_highScore)

        self.score_board()
        self.score_count=0
