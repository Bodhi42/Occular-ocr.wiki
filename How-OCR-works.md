🌐 **English** · [Русский](How-OCR-works-RU)

# What happens when you call OCR?

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

Imagine reading an invoice. You find the lines, read the words, then decide which paragraph or column comes next. Occular follows the same broad steps:

1. **Find text.** Locate the text lines on the page.
2. **Read it.** Turn each line image into characters.
3. **Put it in order.** Arrange the lines into readable text.

For a normal scan, all of this happens with one call:

```python
from occular import ocr

print(ocr("receipt.jpg"))
```

## The lines the reader found

Use detection boxes to distinguish a missed line from a recognition mistake. This example disables deskew so boxes can be drawn over the original input:

```python
from occular import ocr_detailed

lines = ocr_detailed("receipt.jpg", deskew=False)
print("Lines found:", len(lines))
for line in lines[:4]:
    print(line["text"])
```

Actual output:

```text
Lines found: 44
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ООО «Волга-Ритейл»
ИНН 5260998741
```

The notebook's second cell draws the first four outlines with Matplotlib, zoomed to the header. All drawing code is visible in the run below.

![Four detected lines over a legible source header crop](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/text-lines-detail.png)

Detection finds image locations; recognition assigns text to each location. Good boxes can still contain wrong words.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Find and read text lines: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-text-lines.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Text-lines.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)


## What do the extra features add?

| Feature | Example of when it helps |
|---|---|
| [Deskew](Preprocessing) | A scan leans a few degrees |
| [Orientation](Preprocessing) | A photo is sideways or upside down |
| [Dewarp](Preprocessing) | Lines bend around the spine of a book |
| [Reading order](Layout-and-reading-order) | A page has two columns |
| [Tables](Tables) | You need to keep invoice items in their cells |
| [Language model](Decoding-and-confidence) | Some letters are blurry and word context helps |

**Layout analysis** finds larger areas such as paragraphs, tables and pictures. It helps organize the page. You can also [get these areas yourself](Layout-and-reading-order).

## One useful way to debug

A missing line, a misspelled word and mixed-up columns are different problems. Look at [the troubleshooting page](Troubleshooting) to choose what to change first.
