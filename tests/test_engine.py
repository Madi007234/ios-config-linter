import unittest
from ios_config_linter.engine import analyze
from ios_config_linter.reporting import render_html


class IOSTests(unittest.TestCase):
    def test_vty(self):
        r=analyze({"devices":[{"name":"R1","config":"ip ssh version 2\nline vty 0 4\n transport input telnet\n login local\n"}]})
        self.assertEqual(next(x for x in r["rows"] if x["rule"]=="VTY_SSH_ONLY")["status"],"REVIEW")
    def test_redaction(self):
        r=analyze({"devices":[{"name":"R1","config":"enable secret SENSITIVE_EXAMPLE"}]})
        self.assertNotIn("SENSITIVE_EXAMPLE",str(r))
