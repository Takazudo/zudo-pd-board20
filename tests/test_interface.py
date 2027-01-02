"""Check the r3 interface offline without importing the generator."""
import ast
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = (ROOT / "scripts/schgen/board_p_spec.py").read_bytes()


def contract():
    return json.loads((ROOT / "contracts/interface.json").read_text())


class Interface(unittest.TestCase):
    def check_contract(self, data, spec=SPEC):
        self.assertEqual(data["version"], 1)
        self.assertEqual(data["product"], "zudo-pd-board20")
        self.assertEqual(data["revision"], "r3")
        self.assertEqual(data["source"], "Takazudo/zudo-pd@f700caa21759c2ef99a6296e100664f996eb4b43")
        self.assertEqual(data["pcb_sha256"], "3cc1affe9901063b3f6a02d5628bd18698304ada89d8e5bfffde3ff600e5782f")
        self.assertEqual(data["schematic_sha256"], "a69c9d0741cb0313932ca5c1f5daf7c0a20a1e380dcdb054b7ad4597dcbed4e5")
        self.assertEqual(data["intent"], dict(volts=20, amps=5, cable="5 A e-marked", programming_image=None))
        self.assertEqual(data["J1_pad_0"], dict(net="GND", physical_count=4))
        fields = {s.targets[0].id: ast.literal_eval(s.value)
                  for s in ast.parse(spec).body if isinstance(s, ast.Assign)
                  and isinstance(s.targets[0], ast.Name)
                  and s.targets[0].id in {"NETS", "NO_CONNECT", "PROJECT_NAME", "OUT"}}
        self.assertEqual(fields["PROJECT_NAME"], "board-p")
        self.assertEqual(fields["OUT"], "boards/zudo-pd-board20/zudo-pd-board20.kicad_sch")
        expected = {"J1.0": "GND"}
        for ref, nets in data["pins_from_1"].items():
            for i, net in enumerate(nets, 1):
                expected[f"{ref}.{i}"] = net
        actual = {}
        for net, pins in [*fields["NETS"].items(), ("NC", fields["NO_CONNECT"])]:
            for pin in pins:
                if pin.split(".")[0] in {"J1", "J2", "JOUT1", "P1"}:
                    self.assertNotIn(pin, actual)
                    actual[pin] = net
        self.assertEqual(actual, expected)
        self.assertEqual(data["peer"]["product"], "zudo-modular-power20")
        self.assertEqual(data["peer"]["source_directory"], "boards/board-b20-draft")
        self.assertEqual(data["peer"]["pcb_sha256"], "03ca5a249de03a7e755951bcb5a45742dab201d00ddd0205a1d9d620ed2e7da5")
        self.assertEqual(data["peer"]["JOUT1_mates"], "J5")
        self.assertEqual(data["peer"]["pins_from_1"], {
            "J5": ["VIN", "VIN", "NC", "PDOK", "GND", "GND"],
            "P1": ["NC", "PDOK", "GND", "NC"],
        })
        self.assertEqual(hashlib.sha256(spec).hexdigest(), "db8e1529ca227a59232b65604305c65041b545dbaa53809f9c77010c25a1c8f9")

    def test_r3(self):
        self.check_contract(contract())

    def test_reject_changes(self):
        for path, value in [
            (("intent", "volts"), 15),
            (("intent", "programming_image"), "15V.bin"),
            (("pins_from_1", "JOUT1", 2), "NC"),
            (("peer", "pins_from_1", "J5", 2), "ATT"),
            (("peer", "pins_from_1", "P1", 1), "GND"),
            (("J1_pad_0", "physical_count"), 1),
            (("pcb_sha256",), "a4b13a89" + "0" * 56),
            (("pcb_sha256",), "439f80dd" + "0" * 56),
        ]:
            data = target = contract()
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = value
            with self.subTest(path=path, value=value), self.assertRaises(AssertionError):
                self.check_contract(data)

    def test_reject_spec_change(self):
        with self.assertRaises(AssertionError):
            self.check_contract(contract(), SPEC.replace(b"JOUT1.3", b"JOUT1.4"))
