import flet as ft
from dataclasses import dataclass

@dataclass
class task:
    title: str
    priority: int = 1
    done : bool = False
    def describe(self):
        return f"{self.title}  Priority: {self.priority}  Done: {self.done}"
    
    def complete(self):
        self.done = True

    def uncomplete(self):
        self.done = False
    #personal touch: basically to undo a task if you accidentally marked it as done.

    def bump_priority(self):
        self.priority += 1
    #personal touch: increase priority.


def main(page: ft.Page):
    '''page.add(ft.Text(dishes.describe()))
    page.add(ft.Text(grocceries.describe()))
    page.add(ft.Text(fix_car.describe()))'''
    page.add(ft.Text("Task Cards:"))
    page.add(taskcard(title=dishes.title, priority=dishes.priority, done=dishes.done))
    page.add(taskcard(title=grocceries.title, priority=grocceries.priority, done=grocceries.done))
    page.add(taskcard(title=fix_car.title, priority=fix_car.priority, done=fix_car.done))

dishes = task("Dishes", 1)
print(dishes.complete())
grocceries = task("Groceries", 2)
fix_car = task("Fix Car", 3)

@ft.control
class taskcard(ft.Container):
    title: str = ""
    priority: int = 1
    done: bool = False

    def init(self):
        self.content = ft.Column(controls=[
            ft.Text(f"{self.title}", size=20,
                    weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ft.Text(f"Done: {self.done}", size=16, color=ft.Colors.GREEN_900 if self.done else ft.Colors.RED_900),
            #also personal touch: if the task is done, it will be green, if not, it will be red.
            ft.Text(f"Priority: {self.priority}", size=16, color=ft.Colors.BLUE_900),
        ])
        self.bgcolor = ft.Colors.BLUE_50
        self.padding = 12











ft.run(main)