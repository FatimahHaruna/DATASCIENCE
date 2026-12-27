# Gradebook

`gradebook.py` reads student records from a CSV file, assigns letter grades,
prints score statistics, and writes a report sorted from highest to lowest
score.

## Input format

The CSV file must have `name`, `course`, and `score` columns. Scores must be
integers from 0 to 100. Rows with invalid scores are skipped.

## Run

From this directory, run:

```text
python gradebook.py students.csv
```

The program prints the number of valid records, the mean and median scores,
and the highest and lowest scores. It writes the sorted results to
`report.txt` in the current working directory, replacing that file if it
already exists.
