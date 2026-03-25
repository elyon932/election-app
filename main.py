import tkinter as tk
from domain import BallotBox
from interface import ElectionApp

# Application entry point
if __name__ == "__main__":
    # Initializes the domain logic
    ballotbox = BallotBox()
    
    # Initializes the graphical interface
    root = tk.Tk()
    app = ElectionApp(root, ballotbox)
    
    # Starts the main loop
    root.mainloop()