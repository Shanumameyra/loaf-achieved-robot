# Loaf Achieved

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Shanumameyra/loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Shanumameyra/loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A tiny, earnest kitchen robot, dusted in flour from its lost fight with the
flour sack, hoists its first sourdough overhead: tall and proud on one side,
sagging and sliding off the board on the other. One glowing eye wide with
hope, the other squinting shut with pride.

`main.py` draws the whole scene offline and deterministically with Pillow
(supersampled 2x, downscaled to 1024x1024) and writes `/output/entry.png`.
No network, no randomness beyond a fixed seed: every run is byte-identical.

Run: `python3 -P -s main.py`
