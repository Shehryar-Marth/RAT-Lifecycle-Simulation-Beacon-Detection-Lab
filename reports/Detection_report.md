# Detection Report — Synthetic Event Analysis

## Objective

Explore how a defender can characterize the cadence of network events. The dataset is constructed for illustration, not collected from a real network or malware.

## Reproducible method

Run `python3 detect.py examples/synthetic_events.csv`. The analyzer groups by source and destination and computes the event count, mean interval and population standard deviation of intervals.

## Expected results for the supplied fixture

| Group | Events | Mean interval | Std. deviation |
| --- | ---: | ---: | ---: |
| lab-a | 5 | 10.00 s | 0.00 s |
| lab-b | 5 | 10.00 s | 4.85 s |
| health-check | 5 | 10.00 s | 0.00 s |

The regular health-check example illustrates why periodicity alone is not evidence of malware.

## Detection limitations

The experimental Sigma rule selects local lab connection events; it does not calculate intervals, payload sizes or repeated connections. Connection telemetry and repeated application messages on a single TCP connection are different observations. The offline fixture is independent of the Sigma rule. No SIEM validation or packet capture has been performed as part of this revision.

The original text-only lifecycle explanation references MITRE ATT&CK for educational context. The analysis is not an implementation of those adversary techniques.

## Conclusion

Treat timing statistics as a triage signal and investigate legitimate service context before escalating. Do not infer infection from this synthetic exercise.
