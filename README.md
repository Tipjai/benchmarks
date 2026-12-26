# Tipjai benchmarks

[อ่านภาษาไทย](TH.md)

Would you wait 11 more seconds for a ZIP that is 2 MB smaller? What if the upload limit is 67 MB?

These are our own measurements at [Tipjai Research](https://research.tipjai.com/en/). We make the software being tested. The CSV files, calculations and trade-offs are here so you can check the numbers.

![Time to create a ZIP at level 5. Tipjai RAR took 1.48 seconds and 7-Zip took about 13 seconds.](zip.png)

## Check the measurements

Download this repository and run `python check.py` with Python 3.9 or newer. No dependencies or network access required. [Expected output](results.txt). This recalculates the published measurements. To measure your own PC you would need to run the original workloads again.

### Which ZIP fits?

We compressed the 212 MB Silesia corpus on Windows x64 with both tools at level 5. We timed the programs from launch to exit. Each row shows the median of the available runs. Slow jobs got fewer runs. MB here means one million bytes.

| Tool | Runs | Median | Bytes | Fits in 67 MB |
|---|---:|---:|---:|---|
| Tipjai RAR 1.0.0 | 5 | 1.480 s | 67,667,537 | No |
| 7-Zip 26.06 | 3 | 12.968 s | 65,636,396 | Yes |

At level 1 the median for 7-Zip drops to 2.637 seconds, and its ZIP grows to 70,252,453 bytes. Neither level 1 archive fits. [Compare other formats and workloads](https://research.tipjai.com/en/research/archiver-benchmark/).

### How long until the remote desktop responds?

![Median wait for the first frame, with both ends on one computer](remote.png)

| Mode | First frame | Median delay during session |
|---|---:|---:|
| Tipjai Remote Sharpest | 151 ms | 48.4 ms |
| Tipjai Remote Smoothest | 119 ms | 48.4 ms |
| TailRemote | 654 ms | 47.1 ms |

TailRemote took longer to show the first frame and had a slightly lower delay once running. We used seven alternating rounds per configuration after warm-up. Both ends ran on one PC, with the access code already entered. [Read the setup and see the colour test](https://research.tipjai.com/en/research/remote-desktop-benchmark/).

### What does a CPU monitor cost?

![Estimated CPU time in each second of the foreground run](cpu.png)

Both programs ran on one Windows 11 PC. Tipjai Task was in use and Windows Task Manager was minimized. The report estimates CPU time from processor cycles. In 60 seconds, Task Manager used an estimated 9.432 seconds of CPU time versus 1.187 for Tipjai Task. Median private memory was 228.36 MB versus 12.54 MB. This measures the cost of the monitors themselves. [See how the numbers change behind other windows](https://research.tipjai.com/en/research/task-manager-benchmark/).

### Why did the voice laugh at a price?

Of the 60 prompts in the [Thai voice benchmark](https://research.tipjai.com/en/research/thai-tip-alert-benchmark/), two contain 555 in the message and none contain 555 in the amount. That distinction matters in Thai. Five sounds like “ha”. [Hear the bug and the fix](https://research.tipjai.com/en/research/555-baht-is-not-a-laugh/). The prompt file alone cannot reproduce the 33-voice ranking.

## Published data

| Local copy | Original CSV | Rows |
|---|---|---:|
| [zip.csv](zip.csv) | [24 Dec 2026](https://research.tipjai.com/data/archiver/windows-x64.csv) | 467 |
| [remote.csv](remote.csv) | [24 Dec 2026](https://research.tipjai.com/data/remote/rounds.csv) | 21 |
| [task.csv](task.csv) | [23 Dec 2026](https://research.tipjai.com/data/task/seconds.csv) | 240 |
| [voice.csv](voice.csv) | [14 Oct 2026](https://research.tipjai.com/data/thai-tip-alerts-set2.csv) | 60 |

[Watch the short English explanation](https://tipjai.github.io/soundcheck/research-en/)

[Count slow starts in Google Colab](https://colab.research.google.com/github/Tipjai/benchmarks/blob/main/remote.ipynb) / [Notebook](remote.ipynb)

## Which setting opens on time more often?

At 150 ms, Smoothest made it four times and Sharpest three. At 200 ms, Sharpest made it all seven times. We ran both ends on one PC. Change the deadline to see where the order flips.

![At 200 ms, Sharpest met the deadline in 7 of 7 runs, Smoothest in 4 and TailRemote in 0.](remote-deadlines.png)

[Try the slider](https://tipjai.github.io/soundcheck/remote-en/)

[Run offline](remote-starts.ipynb) with Jupyter, Python 3 and Matplotlib. The notebook contains all 21 measurements and the chart.

[Read the remote desktop results without signing in](https://nbviewer.org/github/Tipjai/benchmarks/blob/main/remote-starts.ipynb)

[Explore all 21 startup times and the calculation on Kaggle](https://www.kaggle.com/code/anuthindanoi/tipjai-remote-vs-tailremote-21-startup-tests)

## Which ZIP reaches the other person first?

[Notebook](zip-upload.ipynb) / [Google Colab](https://colab.research.google.com/github/Tipjai/benchmarks/blob/main/zip-upload.ipynb)
