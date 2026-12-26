"""Recalculate selected results from the four published datasets. Python 3.9+."""
import csv
from pathlib import Path
from statistics import median

def load(name, expected):
    with Path(__file__).with_name(name + '.csv').open(encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    if len(rows) != expected:
        raise ValueError(f'{name}: expected {expected} rows, got {len(rows)}')
    return rows

def report():
    archive = load('zip', 467)
    print('ZIP creation: Silesia on Windows x64')
    for app in ('Tipjai RAR', '7-Zip'):
        for level in ('5', '1'):
            runs = [r for r in archive if r['program'] == app
                    and r['data'] == 'silesia' and r['job'] == 'make'
                    and r['format'] == 'zip' and r['level'] == level]
            sizes = {int(r['bytes']) for r in runs}
            if len(sizes) != 1 or any(r['ok'] != 'yes' for r in runs):
                raise ValueError((app, level, sizes))
            times = sorted(int(r['ms']) for r in runs)
            print(f'{app} level {level}: {len(times)} runs, {median(times)} ms, '
                  f'{sizes.pop():,} bytes. All times in ms: {times}')

    print('\nRemote: first frame vs median delay, milliseconds')
    remote = load('remote', 21)
    for app in sorted({r['app'] for r in remote}):
        runs = [r for r in remote if r['app'] == app]
        if sorted(int(r['round']) for r in runs) != list(range(1, 8)):
            raise ValueError(app)
        first = [int(r['first_picture_ms']) for r in runs]
        delay = median(float(r['delay_p50_ms']) for r in runs)
        print(f'{app}: {median(first)} ms ({min(first)} to {max(first)}), {delay} ms')

    print('\nTask: total CPU time and median private memory')
    task = load('task', 240)
    for state in ('in front', 'behind'):
        pairs = []
        for app in ('Tipjai Task ', 'Task Manager beside '):
            runs = [r for r in task if r['app'] == app + state]
            if sorted(int(r['second']) for r in runs) != list(range(1, 61)):
                raise ValueError(app + state)
            cpu = sum(float(r['cpu_ms_per_s']) for r in runs)
            mem = median(float(r['private_mb']) for r in runs)
            print(f'{app}{state}: {cpu:.3f} ms, {mem:.2f} MB')
            pairs.append((cpu, mem))
        print('Task Manager / Tipjai Task:', *(f'{b/a:.1f}x' for a,b in zip(*pairs)))

    voice = load('voice', 60)
    amounts = sum('555' in r['amount_baht'] for r in voice)
    messages = sum('555' in r['message'] for r in voice)
    print(f'\nVoice set 2, occurrences of 555 across 60 prompts: '
          f'{amounts} in amounts, {messages} in messages.')
    print('These are test inputs. No voice ranking is computed here.')

if __name__ == '__main__':
    report()


