# Timer App

A simple timer built in python with tkinter featuring a stopwatch and a countdown

## Description

This is a simple timer built in python with tkinter. There are 2 tabs with the first one and default one being the stopwatch and the second one being the countdown. Both tabs feature a start, stop and reset button with the countdown having a set button. The start buttons start the timers for both modes. For the stopwatch mode it counts up every second and for the countdown mode it counts down every second. The stop button stops the timers for both modes. Pressing start after stopping continues the time from when it was stopped. The reset button sets the timer back to the default value with the stopwatch mode it being 0 hours minutes and second while for the countdown mode it is 5 minutes. The time is displayed in the format HH:MM:SS for both modes. The countdown mode also features an input box where you can type in the desired time as HH:MM:SS. If it is typed it any other way there will be a popup with an error. Seconds and minutes only accept values under 60 seconds while hours can be any integer. All the values have to be an integer. The set button in the countdown mode sets the countdown time to the time in the input box after checking it's valid.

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
