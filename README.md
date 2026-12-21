# Network Beacon Detection Lab

**Defensives IT-Security-Lernprojekt | Python · Netzwerkanalyse · Sigma**

Dieses Projekt untersucht periodische Netzwerkereignisse anhand synthetischer Daten. Ziel ist es, Auffälligkeiten zu erkennen und Fehlalarme kritisch zu beurteilen.

## Schnellstart (ohne Netzwerkverkehr)

Python 3.8+; keine zusätzlichen Bibliotheken erforderlich.

```bash
python3 detect.py examples/synthetic_events.csv
python3 -m unittest -v test_detection
```

Der Offline-Analysator gruppiert Ereignisse nach Quelle und Ziel und berechnet Anzahl, mittleren Zeitabstand und Standardabweichung. Regelmäßige Ereignisse können auch von legitimen Diensten stammen.

## Aufbau

| Datei | Zweck |
| --- | --- |
| `detect.py` | Offline-Analyse synthetischer CSV-Ereignisse |
| `examples/synthetic_events.csv` | Reproduzierbare Beispieldaten, keine echten Mitschnitte |
| `reports/Detection_report.md` | Ergebnisse, Fehlalarme und Grenzen |
| `rules/beacon_fixed.yml` | Experimentelle Sigma-Regel für lokale Laborereignisse |
| `trojan_lab.py` | Bestehende textbasierte Lifecycle-Demonstration und lokale Netzwerkübung |
| `test_detection.py` | Automatisierte Offline-Tests |

## Sicherheitsgrenzen

Die ursprüngliche Netzwerkübung ist auf localhost begrenzt. Sie enthält keine Fernsteuerung, Persistenz oder Datendiebstahl-Funktionen. Die empfohlenen Offline-Tests benötigen keine Netzwerkverbindung und starten die Netzwerkübung nicht. Die statische Prüfung der Host-Konstante ist keine vollständige Sicherheitsprüfung.

Die Sigma-Regel ist ein experimenteller Hinweis für passende Windows-Netzwerkereignisse, kein Nachweis für Schadsoftware. Sie wurde nicht in einem SIEM validiert. Es liegen keine verifizierten Wireshark-Mitschnitte vor.

## Lernziele

- Netzwerkprotokollierung und einfache statistische Auswertung
- Defensive Erkennung und Fehlalarme
- Einordnung von Bedrohungen mit MITRE ATT&CK
- Reproduzierbare Tests und nachvollziehbare Dokumentation

KI-gestützte Überarbeitung von Dokumentation, Offline-Auswertung und Tests. Kein produktionsreifes Sicherheitssystem.
