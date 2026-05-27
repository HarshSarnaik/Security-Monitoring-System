import random

class SecurityAI:

    def analyze(self,data):

        score=0

        sensor=data["sensor"]

        value=data["value"]

        if sensor=="motion":
            if value>70:
                score+=50

        elif sensor=="temperature":
            if value>55:
                score+=40

        elif sensor=="door":
            if value=="forced":
                score+=90

        elif sensor=="smoke":
            if value>60:
                score+=100

        elif sensor=="camera":
            if value=="unknown_person":
                score+=80


        level="SAFE"

        if score>30:
            level="WARNING"

        if score>70:
            level="DANGER"

        return {
            "score":score,
            "level":level
        }


security_ai=SecurityAI()