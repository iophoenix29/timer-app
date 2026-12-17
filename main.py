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
        self.time_label=tk.Label(self.root,text="0",font=("Comfortaa",48))
        self.time_label.pack()

        self.start_button=tk.Button(self.root,text="Start",command=self.start, width=10, height=1)
        self.start_button.pack()

        self.stop_button=tk.Button(self.root,text="Stop",command=self.stop, width=10, height=1)
        self.stop_button.pack()

        self.reset_button=tk.Button(self.root,text="Reset",command=self.reset, width=10, height=1)
        self.reset_button.pack()

    def update_time(self):
        if self.running:
            self.time+=1
            self.time_label.config(text=str(self.time))
            self.root.after(1000,self.update_time)

    def start(self):
        if not self.running:
            self.running=True
            self.update_time()

    def stop(self):
        if self.running:
            self.running=False

    def reset(self):
        self.time=0
        self.time_label.config(text=str(self.time))
        self.running=False


if __name__=="__main__":
    app=timer_app()
    app.root.mainloop()
