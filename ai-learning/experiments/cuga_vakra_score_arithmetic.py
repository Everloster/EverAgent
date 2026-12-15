"""按 IBM 文章公布的百分比复算；不是 VAKRA 模型评测或消融实验。"""

from decimal import Decimal


if __name__ == "__main__":
    scores = (
        ("BI APIs", "47.2", "41.9"),
        ("Tool Selection", "67.9", "50.4"),
        ("Multihop", "52.8", "27.9"),
        ("Multihop with policy", "33.4", "18.7"),
    )
    for capability, cuga, reference in scores:
        difference = Decimal(cuga) - Decimal(reference)
        print(f"{capability}: {cuga}% - {reference}% = {difference} percentage points")
    print("Reported initial sample to final multihop: 52.8 - 19 =", Decimal("52.8") - Decimal("19"))
    print("Capability 4 against GPT-5.5 ReAct: 33.4 - 28.8 =", Decimal("33.4") - Decimal("28.8"))
