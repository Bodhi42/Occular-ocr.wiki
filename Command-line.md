# Read files from your terminal

## One file

```bash
ocr scan.png
ocr document.pdf
```

The recognized text appears in the terminal. Save image text to a file with:

```bash
ocr scan.png > result.txt
```

## A folder of scans

```bash
ocr ./scans ./out
```

You get one `.txt` file per input file in `./out`. Files must be directly in `./scans`; subfolders aren't traversed.

## Useful options

| Want to… | Run |
|---|---|
| Read a sideways image | `ocr photo.jpg --orientation` |
| Keep table cells together | `ocr invoice.png --tables` |
| Choose Ukrainian | `ocr scan.png --lang uk` |
| Replace old PDF OCR results | `ocr scan.pdf --force-ocr` |
| Use two workers | `ocr scan.pdf --workers 2` |
| Save text and coordinates as JSON | `ocr scan.png --out result.json` |

Use `python -m occular` in place of `ocr` if you want to select a particular Python environment. Run `ocr --help` for the full list.

## Save a JSON result from the terminal

The first command writes `result.json`. The second displays that file in a Linux/macOS terminal.

![Actual terminal commands saving and displaying an OCR JSON file](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/terminal-save-json.png)

[Download sample.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sample.png).

<details>
<summary>Batch naming, JSON and other details</summary>

Files with the same stem, such as `scan.png` and `scan.pdf`, both write `scan.txt`. Give them distinct names or separate output folders. Existing output files can be overwritten.

Batch output is `.txt`; `--out` and `--json` are single-file options. Check the final success count because failed batch files can be skipped.

PDF text output includes page headers. Image loading reads one frame of TIFF/GIF files. Orientation correction is image-only in 0.5.1.

The CLI also accepts `--gpu`, `--dpi`, `--no-reading-order`, `--model` and `--json`. Use Python for dewarping, LM and thread controls.

</details>
