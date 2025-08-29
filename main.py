import database
import gui

if __name__ == "__main__":
    database.init_db()   # Create DB if not exists
    gui.run_gui()        # Start GUI
