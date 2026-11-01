# Get text out of your documents

Occular-OCR is an all-in-one OCR toolkit built specifically for document processing.

## Document → result

A synthetic receipt from the demo notebook, read with Occular-OCR 0.5.1.

<table>
<tr><th>Document</th><th>Recognized text (excerpt)</th></tr>
<tr>
<td valign="top"><a href="https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg"><img src="https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg" width="240" alt="Synthetic receipt photo from the demo notebook"></a></td>
<td valign="top"><pre>СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
00О «Волга-Ритейл»
ИНН 5260998741
Смена 214
Чек 1073
КАССОВЫЙ ЧЕК / ПРИХОД
Молоко «Летний луг» 3,2% 900 мл
2 x 89,90
179,80
Хлеб «Бородинский» нарезка 390 г
62,50
1 x 62.50
Сыр «Пошехонский» 45% вес
308,59
0,412 x 749,00
…</pre></td>
</tr>
</table>

[Download the receipt](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg) · [Full OCR output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.txt)

## Try it

Install once:

```bash
pip install occular-ocr
```

Read a document:

```bash
ocr scan.png
```

The text appears in your terminal. You can use `scan.pdf` instead. The first run downloads the models, so it takes longer.

**Using Python?** [Start with this three-line example →](Getting-started)

## What would you like to do?

- **Fix a tilted or sideways photo** → [Straighten the page](Preprocessing)
- **Read a page with two columns** → [Keep the right reading order](Layout-and-reading-order)
- **Get a table out of an invoice** → [Recognize tables](Tables)
- **Read a PDF with an old or broken text layer** → [Work with PDFs](PDFs-and-coordinates)
- **Read Ukrainian, Kazakh or another supported language** → [Choose a language](Languages)
- **Process a folder of scans** → [Use the command line](Command-line)

Something looks wrong? [Find your symptom here →](Troubleshooting)
