import tkinter as tk
from tkinter import ttk, messagebox

class timer_app():
    def __init__(self):
        # Variables
        self.root=tk.Tk()
        self.root.title("Timer")
        self.time=0
        self.running=False
        self.countdown_time=0
        self.countdown_running=False

        self.create_widgets()

    def create_widgets(self):
        notebook=ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True)

        # Tabs
        stopwatch_tab=ttk.Frame(notebook)
        countdown_tab=ttk.Frame(notebook)
        notebook.add(stopwatch_tab, text="Stopwatch")
        notebook.add(countdown_tab, text="Countdown")

        # Stopwatch
        
        # Time Label
        self.time_label=tk.Label(stopwatch_tab,text="00:00:00",font=("Comfortaa",48))
        self.time_label.pack()
        
        # Start Button
        self.start_button=tk.Button(stopwatch_tab,text="Start",command=self.start, width=10, height=1)
        self.start_button.pack()

        # Stop Button
        self.stop_button=tk.Button(stopwatch_tab,text="Stop",command=self.stop, width=10, height=1)
        self.stop_button.pack()

        # Reset Button
        self.reset_button=tk.Button(stopwatch_tab,text="Reset",command=self.reset, width=10, height=1)
        self.reset_button.pack()

        # Countdown Timer
        
        # Set Time Entry
        ttk.Label(countdown_tab, text="Set time (HH:MM:SS)").pack(pady=(10, 5))
        self.time_entry=tk.Entry(countdown_tab, font=("Comfortaa",20), justify="center")
        self.time_entry.insert(0, "00:05:00")
        self.time_entry.pack(padx=10)

        self.countdown_label=tk.Label(countdown_tab,text="00:05:00",font=("Comfortaa",48))
        self.countdown_label.pack(pady=10)

        # Set Button
        set_button=tk.Button(countdown_tab,text="Set",command=self.set_countdown,width=10,height=1)
        set_button.pack(pady=2)

        # Start Button
        countdown_start_button=tk.Button(countdown_tab,text="Start",command=self.start_countdown,width=10,height=1)
        countdown_start_button.pack(pady=2)

        # Stop Button
        countdown_stop_button=tk.Button(countdown_tab,text="Stop",command=self.stop_countdown,width=10,height=1)
        countdown_stop_button.pack(pady=2)

        # Reset Button
        countdown_reset_button=tk.Button(countdown_tab,text="Reset",command=self.reset_countdown,width=10,height=1)
        countdown_reset_button.pack(pady=2)

    # Stopwatch
    def update_time(self):
        if self.running:
            # Add 1 second
            self.time+=1
            # Update the time label
            self.time_label.config(text=self.format_time())
            # Wait 1 second and call update_time again
            self.root.after(1000,self.update_time)

    # Stopwatch and Countdown
    def format_time(self):
        # Calculate hours, minutes, and seconds
        hours, remainder = divmod(self.time, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    # Countdown
    def format_countdown_time(self):
        # Convert countdown seconds into an HH:MM:SS display.
        hours, remainder = divmod(self.countdown_time, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    # Countdown
    def parse_time(self, value):
        # Validate the entered HH:MM:SS value and convert it to seconds.
        parts=value.strip().split(":")
        
        # Check if the input has exactly three parts (HH, MM, SS)
        if len(parts) != 3:
            raise ValueError

        hours, minutes, seconds = (int(part) for part in parts)
        
        # Validate the time values
        if hours < 0 or minutes < 0 or seconds < 0 or minutes >= 60 or seconds >= 60:
            raise ValueError

        return hours * 3600 + minutes * 60 + seconds

    # Countdown
    def set_countdown(self):
        # Apply the time entered by the user to the countdown.
        if self.countdown_running:
            return

        try:
            self.countdown_time=self.parse_time(self.time_entry.get())
        except (TypeError, ValueError):
            messagebox.showerror("Invalid Time", "Enter a time as HH:MM:SS.")
            return

        self.countdown_label.config(text=self.format_countdown_time())

    # Countdown
    def update_countdown(self):
        # Decrease the countdown once per second and show an alert at zero.
        if not self.countdown_running:
            return

        if self.countdown_time <= 0:
            self.countdown_running=False
            messagebox.showinfo("Timer", "Time is up!")
            return

        self.countdown_time-=1
        self.countdown_label.config(text=self.format_countdown_time())
        self.root.after(1000, self.update_countdown)

    # Countdown
    def start_countdown(self):
        # Start the countdown, loading the entered time when needed.
        if not self.countdown_running:
            if self.countdown_time == 0:
                try:
                    self.countdown_time=self.parse_time(self.time_entry.get())
                except (TypeError, ValueError):
                    messagebox.showerror("Invalid Time", "Enter a time as HH:MM:SS.")
                    return
                self.countdown_label.config(text=self.format_countdown_time())

            if self.countdown_time > 0:
                self.countdown_running=True
                self.update_countdown()

    # Countdown
    def stop_countdown(self):
        # Pause the countdown without changing the remaining time.
        self.countdown_running=False

    # Countdown
    def reset_countdown(self):
        # Restore the countdown to its default five-minute value.
        self.countdown_running=False
        self.countdown_time=0
        self.time_entry.delete(0, tk.END)
        self.time_entry.insert(0, "00:05:00")
        self.countdown_label.config(text="00:05:00")

    # Stopwatch
    def start(self):
        if not self.running:
            self.running=True
            self.update_time()

    # Stopwatch
    def stop(self):
        if self.running:
            self.running=False

    # Stopwatch
    def reset(self):
        self.time=0
        self.time_label.config(text="00:00:00")
        self.running=False


if __name__=="__main__":
    app=timer_app()
    app.root.mainloop()
