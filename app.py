from ios_config_linter.engine import analyze
from ios_config_linter.reporting import main

if __name__ == "__main__":
    raise SystemExit(main('IOS Configuration Linter', analyze))
