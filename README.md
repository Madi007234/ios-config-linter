# IOS Configuration Linter

Rule-driven offline Cisco configuration review with remediation suggestions.

**Python 3.10+ · No runtime dependencies · Offline-first · JSON / CSV / Markdown / HTML**

## Why use it?

Analyze multiple sanitized startup/running configurations; inspect SSH, VTY management, HTTP server, logging and SNMP policy indicators without connecting to devices.

## Quick start

```bash
git clone https://github.com/Madi007234/ios-config-linter.git
cd ios-config-linter
python app.py examples/sample.json
python app.py examples/sample.json --format html --output report.html
```

Open `report.html` in any browser. The report includes summary metrics and a searchable table; it requires no server or JavaScript libraries.

## Example input

```json
{
  "devices": [
    {
      "name": "edge-01",
      "config": "hostname edge-01\nip ssh version 2\nservice password-encryption\nno ip http server\nno ip http secure-server\nlogging host 192.0.2.10\nline vty 0 4\n login local\n transport input ssh\n!"
    }
  ]
}
```

## CLI reference

| Option | Purpose |
| --- | --- |
| `FILE` | JSON input with the structure shown above |
| `--format json\|csv\|markdown\|html` | Select format (default JSON) |
| `--output PATH` | Write locally instead of printing |
| `--strict` | Exit 2 when actionable findings exist; invalid input exits 1 |

## Architecture

```mermaid
flowchart LR
    A[JSON input] --> B[Domain validation]
    B --> C[Analysis engine]
    C --> D[Structured result]
    D --> E[JSON / CSV / Markdown / HTML]
```

`app.py` handles arguments, `ios_config_linter/engine.py` owns domain rules, `reporting.py` renders results, and `tests/` exercises correctness and failure cases.

## Example report

[Open the generated demonstration report](examples/demo.html) (download and open locally). All example data is synthetic.

## Development

```bash
python -m unittest discover -s tests -v
```

## Assumptions and limitations

This is a small heuristic ruleset, not a CIS-certified compliance tool. IOS defaults, explicit negation, platform variants, and full AAA semantics require manual review. Never commit real credentials or configs.

## Contributing

Open an issue describing a reproducible example, expected result, and actual result. Add a test for domain changes; never include credentials or private data.

## Project status

Version 0.2.0 is an educational, AI-assisted portfolio prototype. It is not a certified or production-grade product. Test on representative inputs before use.


## Local summary / Сводка

Counts devices with at least one item to review. Multiple findings for one device count once.

Показывает число устройств, требующих проверки. Несколько предупреждений по одному устройству считаются один раз.

Install Python 3.10 or newer and open a terminal from the repository directory.
Установи Python 3.10 или новее и открой терминал в папке репозитория.

**Windows (PowerShell):**

```powershell
py -3 app.py examples/sample.json --format html --output report.html
py -3 -m unittest discover -s tests -v
```

**Linux and macOS:**

```bash
python3 app.py examples/sample.json --format html --output report.html
python3 -m unittest discover -s tests -v
```

Open report.html in a browser. Открой report.html в браузере. Если Windows не узнаёт команду py, попробуй python.
