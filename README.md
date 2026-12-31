# AI YouTube Trend Tracker

A command-line Python program that tracks videos and ranks them by how fast they are gaining views.

This is the first step of a larger project to find trends on YouTube using real data and machine learning.

## Features

- Add a video with its title, views and hours since upload
- List all saved videos
- Search videos by title (ignores capital letters)
- Rank videos by views per hour
- Export the list to a CSV file
- Save data in a JSON file, so it stays after you close the program

## How to run

You need Python 3. No extra libraries are required.

```bash
git clone https://github.com/seka-123098/AI-youtube-trend-tracker.git
cd AI-youtube-trend-tracker
python mini_tracker.py
```

Then choose an option from the menu:

```
1.Add  2.list  3.Search  4.Rank   5.Export  6.Quit
```

## Example

For a video with 12000 views, uploaded 6 hours ago, ranking shows:

```
Gaming Moments: 2000 views per hour
```

## What I practised

Functions, loops, lists and dictionaries, sorting, error handling, and reading and writing JSON and CSV files.

## Next steps

- Fetch real video data with the YouTube Data API
- Store view counts over time to detect fast-growing videos
- Group videos into topics using machine learning

The program does not use AI yet. Video data is currently entered by hand.
