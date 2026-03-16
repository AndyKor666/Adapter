from Controller.controller import AdapterController
from View.view import ConsoleView

def main():
    view = ConsoleView()
    controller = AdapterController(view)
    controller.run()

if __name__ == "__main__":
    main()