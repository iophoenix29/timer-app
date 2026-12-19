# Timer App

A simple timer built in python with tkinter featuring a stopwatch and a countdown

## Description

### Basic

This is a simple timer built in python with tkinter. There are 2 tabs with the first one and default one being the stopwatch and the second one being the countdown. Both tabs feature a start, stop and reset button with the countdown having a set button. The time is displayed in the format HH:MM:SS for both modes, with H standing for hours, M standing for minutes and S standing for seconds.

### Stopwatch mode

The stopwatch is available in the first, default tab and measures elapsed time in whole seconds. It begins at `00:00:00` and displays the time in `HH:MM:SS` format, so `01:30:15` represents one hour, 30 minutes, and 15 seconds.

* **Start:** Begins counting up from the displayed time. If the stopwatch is already running, additional presses do not start duplicate timers.
* **Stop:** Pauses the stopwatch without changing the elapsed time. Pressing **Start** resumes counting from the currently displayed second.
* **Reset:** Stops the stopwatch and immediately restores the display to `00:00:00`, clearing any elapsed time.

The stopwatch updates once per second and does not track or retain milliseconds. Resume and stop actions therefore use the exact whole-second value shown on the display.

### Countdown mode

The countdown is available in the second tab and starts at the default value of `00:05:00`. An input box above the display lets you enter a duration in `HH:MM:SS` format, such as `01:30:15` for one hour, 30 minutes, and 15 seconds.

When entering a time, use three colon-separated integer values:

* Hours must be zero or greater.
* Minutes must be between `00` and `59`.
* Seconds must be between `00` and `59`.

If a value is missing, is not an integer, contains negative values, or uses invalid minute or second values, the app displays an error with the instruction: `Enter a time as HH:MM:SS.`

* **Set:** Applies the valid time from the input box to the countdown display. The Set button cannot change a countdown while it is running.
* **Start:** Begins decreasing the countdown once per second. If the remaining time is zero, Start first loads and validates the time from the input box.
* **Stop:** Pauses the countdown without changing or resetting the remaining time. Pressing **Start** resumes from the displayed second.
* **Reset:** Stops the countdown and restores it to the default value of `00:05:00`.

The countdown updates in whole seconds and does not account for milliseconds. When it reaches `00:00:00`, it stops automatically and displays a `Time is up!` notification.

### Layout

The app window contains a tabbed notebook that expands to fill the available window area. The notebook switches between one stopwatch tab and one countdown tab, while keeping both tabs on a simple, vertically stacked layout.

| Window area | Widget | Position |
| --- | --- | --- |
| Main window | Title: `Timer` | Window title bar |
| Main window | Tabbed notebook | Fills the window |
| Notebook | Stopwatch tab | First tab, selected by default |
| Notebook | Countdown tab | Second tab |

#### Stopwatch layout

The stopwatch uses a single centered column. The elapsed-time label appears first, followed by the three controls in order.

| Position | Widget | Text or default |
| ---: | --- | --- |
| 1 | Time label | `00:00:00` |
| 2 | Start button | `Start` |
| 3 | Stop button | `Stop` |
| 4 | Reset button | `Reset` |

#### Countdown layout

The countdown also uses a single column. The time-entry label and input field appear above the countdown display, and the controls appear beneath it.

| Position | Widget | Text or default |
| ---: | --- | --- |
| 1 | Input label | `Set time (HH:MM:SS)` |
| 2 | Time entry | `00:05:00` |
| 3 | Countdown label | `00:05:00` |
| 4 | Set button | `Set` |
| 5 | Start button | `Start` |
| 6 | Stop button | `Stop` |
| 7 | Reset button | `Reset` |

## Getting started

### Dependencies

* vscode or another coding enviroment
* python 3.14.4
* tkinter 8.6.17

### Installing

* Download files from this repository
* A guide on how to do that can be found [here](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-files-from-github)

### Executing program
* go to the project directory using `cd`
* in the terminal run `python3 main.py`

## Help

You can check if you have the correct versions of python and tkinter installed. If there is a crash report it on the issues tab in the repo.

## Authors

* made by iophoenix
* some help from copilot

## Acknowledgments

* [cs50](https://www.edx.org/learn/computer-science/harvard-university-cs50-s-introduction-to-computer-science), for helping me learn basics of programming and problem solving
* [stack overflow](https://stackoverflow.com) for helping me with weird issues with tkinter

## Plans for the future

* Handling for a too large number of hours in the countdown mode
* Quick timers