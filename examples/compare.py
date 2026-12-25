from occular import ocr_detailed

for mode in (True, False):
    print(f"lm={mode}")
    lines = ocr_detailed("receipt-header-pao.png", lm=mode)
    for line in lines:
        print(f"{line['confidence']:.3f}  {line['text']}")
