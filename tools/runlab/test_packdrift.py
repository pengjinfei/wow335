import gzip
import tempfile
import unittest
from pathlib import Path

import packdrift


class EngagesTest(unittest.TestCase):
    def test_first_engage_per_spawn_and_soft_victim(self):
        rows = [
            "1\tstate\t1116\t0\t0\t0\t0\tpos:1.0,2.0,3.0",
            "1\tstate\t1118\t0\t0\t0\t0\tpos:1.0,2.0,3.0",
            "2\tstate\t49\t0\t0\t29774\t604\tunit:pos=5.00,6.00,7.00 o=3.00 combat=false",
            "3\tstate\t49\t1118\t0\t29774\t0\tcreature_engage:victim=A victim_member=true pos=5.00,6.00,7.00 "
            "nearest_member=1.0 origin:spawn_id=127027 summoner=x",
            "4\tstate\t49\t1116\t0\t29774\t0\tcreature_engage:victim=B victim_member=true pos=9.00,9.00,9.00 "
            "nearest_member=1.0 origin:spawn_id=127027 summoner=x",
            "5\tstate\t50\t1116\t0\t29774\t0\tcreature_engage:victim=B victim_member=true pos=1.00,1.00,1.00 "
            "nearest_member=1.0 origin:spawn_id=127028 summoner=x",
            "6\tstate\t51\t1116\t0\t1\t0\tcreature_engage:victim=B victim_member=true pos=1.00,1.00,1.00 "
            "nearest_member=1.0 origin:spawn_id=0 summoner=x",
        ]
        with tempfile.TemporaryDirectory() as lane:
            with gzip.open(Path(lane, "events.tsv.gz"), "wt") as f:
                f.write("\n".join(rows) + "\n")
            map_id, first = packdrift.engages(lane)
        self.assertEqual(map_id, "604")
        self.assertEqual(first, {"127027": (5.0, 6.0, 7.0, True), "127028": (1.0, 1.0, 1.0, False)})


if __name__ == "__main__":
    unittest.main()
