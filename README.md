# Timer App

A simple timer built in python with tkinter featuring a stopwatch and a countdown

## Description

### Basic

This is a simple timer built in python with tkinter. There are 2 tabs with the first one and default one being the stopwatch and the second one being the countdown. Both tabs feature a start, stop and reset button with the countdown having a set button. The time is displayed in the format HH:MM:SS for both modes, with H standing for hours, M standing for minutes and S standing for seconds.

### Stopwatch mode

The start button start the timer for the mode. The timer counts up every second. The stop button stops the timer. Pressing start after stopping continues the time from when it was stopped. However, it doesn't account for milliseconds so it acts as if the timer was stopped on the exact second shown. The reset button sets the timer back to the default value being 00:00:00.

### Countdown mode

The countdown mode features an input box where you can type in the desired time as HH:MM:SS, which isn't in the stopwatch mode. If the time is typed in incorrectly there will be a popup with an error message saying 'Enter a time as HH:MM:SS'. The hours, minutes and seconds in the input have to be integers or else an error will show. The inputted minutes and seconds need to have a value which is less than 60 or else an error will be shown. The start button starts the timer and it counts down every second. The stop button stops timer without resetting it. Pressing the start button after the stop button doesn't reset the timer and continues it from where it was left off. However, same as with the stopwatch mode the timer doesn't account for milliseconds so it acts as if the timer was stopped on the exact second shown. The set button in the countdown mode sets the countdown time to the time in the input box after checking it's valid. The reset button sets the time to the default 5 minutes or 00:05:00.

### Layout

The layout for both modes of the timer is a singular column with the time display and buttons. For the stopwatch mode the top element is the time display itself while for the countdown mode it is the input box for the time. The buttons are below the time display for both the countdown and stopwatch modes.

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