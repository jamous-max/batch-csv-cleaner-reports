## Overview

A professional portfolio project demonstrating automated batch CSV cleaning and reporting using Python.
It reads all CSV files from an input folder, cleans each one, and saves the cleaned version separately.
For each file, it also creates a report showing how many rows were cleaned and missing values handled.



## What this project does

* Reads all CSV files from the input folder
* Skips empty or unreadable CSVs
* Cleans each CSV:
  * Removes completely empty rows
  * Fills missing values with empty text
  * Normalizes text (lowercase and trims spaces)
* Saves a cleaned CSV file per input file
* Generates a TXT report per file showing cleaning stats



## Project Structure

```
input/          # put your raw CSV files here
output/         # cleaned CSV files will be saved here
reports/        # TXT reports will be saved here
src/
  |-- main.py        # orchestrates the workflow
  |-- loader.py      # loads a single CSV
  |-- file_loader.py # handles multiple CSVs safely
  |-- cleaner.py     # cleans a dataframe
  |-- reporter.py    # creates and saves reports
```



## Notes

* Empty or unreadable CSVs are skipped automatically
* Each CSV file gets its own cleaned version and report
* Designed to be simple, modular, and easy to extend

Last updated: December 2026


## Copyright and usage

This project is published solely for professional portfolio and demonstration purposes. It is not an open-source project.

Copyright (c) 2026 Ola Jamous (GitHub: @jamous-max). All rights reserved. See [LICENSE](LICENSE).
