# ️Workout Tracker (Nutritionix + Sheety)

A Python project that takes your natural language exercise input (e.g. `"ran 30 minutes"`)  
and logs it automatically into a Google Sheet via the Sheety API.



## Features
- Accepts plain text exercise input
- Uses [Nutritionix API](https://developer.nutritionix.com/) to calculate duration, calories, etc.
- Logs the result into your Google Sheet via [Sheety API](https://sheety.co/)
- Simple, clear structure with config file



## Setup

1. **Clone this repo**
   ```bash
   git clone https://github.com/toyontewo/workout-tracker.git
   cd workout-tracker
   python main.py
    ````


##  Example


Enter your exercise: swam for 1 hour, 
Added workout: swimming | 60.0 mins | 500 kcal


## Notes

* Ensure your Sheety sheet has columns: `date`, `name`, `duration`, `calories`
* Each exercise is logged as a new row
* Extendable for multiple exercises in one query

