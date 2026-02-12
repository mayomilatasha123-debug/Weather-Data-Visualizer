# Weather Data Visualizer

## Overview

Weather Data Visualizer is a Python desktop application that allows users to load CSV weather datasets and generate interactive visualizations through a graphical user interface (GUI). The application combines data processing, visualization, and modern interface design to provide an easy way to explore weather data without writing code.

The program uses Pandas for data handling, Matplotlib for chart generation, and Tkinter for building the graphical interface. Users can select different columns from their dataset and visualize relationships between variables using various chart types.

## Features

- Load CSV files directly from your computer
- Automatic detection of numeric and categorical columns
- Dynamic selection of X-axis and Y-axis parameters
- Multiple chart types including:
  - Line Chart
  - Scatter Plot
  - Bar Chart
  - Area Chart
  - Line + Scatter
- Automatic data aggregation for large datasets
- Dark-themed modern user interface
- Embedded matplotlib visualization inside the GUI window
- Data validation and error handling
- Includes sample dataset for testing

## Technologies Used

- Python
- Tkinter (GUI development)
- Pandas (data processing and analysis)
- Matplotlib (data visualization)

## Installation

1. Download or clone the project to your computer.

2. Install the required dependencies using pip:

   pip install -r requirements.txt

Note: Tkinter is included with most standard Python installations, so it usually does not need to be installed separately.

## How to Run

Open a terminal or command prompt, navigate to the project folder, and run:

   python weather_app.py

This will launch the application window.

## Usage

1. Click the "Load Weather Data" button.
2. Select a CSV file from your computer.
3. You can use the included `sample_data.csv` file to quickly test the application.
4. Choose an X-axis parameter from the dropdown menu.
5. Choose a Y-axis parameter (numeric column) from the dropdown menu.
6. Select a chart type.
7. Click "Generate Visualization" to display the chart.

The visualization will appear inside the application window.

## Data Requirements

- File must be in CSV format.
- Dataset must contain at least two columns.
- At least one column must contain numeric data for visualization.

The application automatically attempts to convert columns to numeric types where possible and will average values when working with large datasets or categorical X-axis data.

## Project Structure

weather_app.py     - Main application file
sample_data.csv    - Example dataset for testing the application
requirements.txt   - List of required Python libraries
README.md          - Project documentation

## Notes

- The application automatically aggregates data when:
  - The dataset contains more than 200 rows, or
  - The selected X-axis column contains categorical values.
- Error messages and status indicators help guide users when incorrect inputs are selected.

## Author

Weather Data Visualizer Project

