import tkinter as tk

class timer_app():
    def __init__(self):
        # Variables
        self.root=tk.Tk()
        self.time=0
        self.running=False

        self.create_widgets()

    def create_widgets(self):
        # Create widgets
        
        # Time Label
        self.time_label=tk.Label(self.root,text="00:00:00",font=("Comfortaa",48))
        self.time_label.pack()
        
        # Start Button
        self.start_button=tk.Button(self.root,text="Start",command=self.start, width=10, height=1)
        self.start_button.pack()

        # Stop Button
        self.stop_button=tk.Button(self.root,text="Stop",command=self.stop, width=10, height=1)
        self.stop_button.pack()

        # Reset Button
        self.reset_button=tk.Button(self.root,text="Reset",command=self.reset, width=10, height=1)
        self.reset_button.pack()

    def update_time(self):
        if self.running:
            # Add 1 second
            self.time+=1
            # Update the time label
            self.time_label.config(text=self.format_time())
            # Wait 1 second and call update_time again
            self.root.after(1000,self.update_time)

    def format_time(self):
        # Calculate hours, minutes, and seconds
        hours, remainder = divmod(self.time, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def start(self):
        if not self.running:
            self.running=True
            self.update_time()

    def stop(self):
        if self.running:
            self.running=False

    def reset(self):
        self.time=0
        self.time_label.config(text="00:00:00")
        self.running=False


if __name__=="__main__":
    app=timer_app()
    app.root.mainloop()
