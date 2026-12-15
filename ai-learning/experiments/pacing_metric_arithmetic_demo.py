"""复算文章数字的教学解释；不复现 Anthropic 或 Epoch 的模型评测。"""

import math


if __name__ == "__main__":
    losses = (0.904, 0.902, 0.876)
    for loss in losses:
        print(f"assuming natural logarithm: L={loss:.3f}, PPL={math.exp(loss):.6f}")
    print(f"0.904 -> 0.902: hypothetical PPL change={(math.exp(-0.002)-1)*100:.6f}%")
    before, after = 127, 149
    for offset in (0, 1000):
        percentage = (after - before) / (before + offset) * 100
        print(f"score offset={offset}: difference={after-before}, apparent growth={percentage:.6f}%")
