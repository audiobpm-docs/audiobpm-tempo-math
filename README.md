# audiobpm-tempo-math

Pure Python BPM-to-millisecond delay time, reverb pre-delay, and LFO frequency (Hz) calculator.

## Usage
```bash
python3 bpm_delay_ms.py --bpm 128
```

| Subdivision | 100 BPM | 120 BPM | 128 BPM |
|---|---|---|---|
| 1/4 | 600.0 ms | 500.0 ms | 468.75 ms |
| 1/8D | 450.0 ms | 375.0 ms | 351.56 ms |
| 1/8 | 300.0 ms | 250.0 ms | 234.38 ms |
| 1/16 | 150.0 ms | 125.0 ms | 117.19 ms |

Free browser tool: [AudioBPM BPM to ms](https://audiobpm.com/bpm-to-ms/)
