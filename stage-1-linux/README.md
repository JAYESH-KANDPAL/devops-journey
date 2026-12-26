# Stage 1: Linux and the terminal

## Mini project: server health report

`health.sh` in this folder:

- Prints the date, logged-in user, disk usage, free memory, and top 5 processes by memory
- Saves output to `reports/health-YYYY-MM-DD-HH.txt`
- Prints a `WARNING` line if root disk usage is above `THRESHOLD` (default `80`)
- Can run every hour via `cron`

## Setup and run

```bash
chmod +x health.sh
./health.sh
```

To test the warning, temporarily run with a 1% threshold:

```bash
THRESHOLD=1 ./health.sh
```

To schedule it hourly with `cron`, run `crontab -e` and add (replace `/path/to/devops-journey` with your actual path):

```cron
0 * * * * /path/to/devops-journey/stage-1-linux/health.sh
```

## Done when

- [ ] `./health.sh` runs (it needs execute permission)
- [ ] At least 3 hourly reports appeared on their own via cron
- [ ] Changing the limit to 1% makes the warning appear

## Explain it

- **What does `chmod +x` change, and why did the script not run without it?**
  It adds the execute permission bit to the file. Linux will not run a file as a program with `./health.sh` unless execute permission is set.
- **What does each part of your cron line mean?**
  `0 * * * *` means: minute `0`, every hour (`*`), every day of month (`*`), every month (`*`), every day of week (`*`). The part after it is the command to run.
- **What does `|` do in your script?**
  A pipe sends the stdout (output) of the command on the left directly into the stdin (input) of the command on the right, like passing `ps` output into `head` to keep only the top lines.
