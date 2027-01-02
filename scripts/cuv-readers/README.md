# Ten Traditional Chinese reading pairs

These are separate study aids for John, Luke, Ruth, Joshua, Judges, 1 Samuel, 1 Kings, 2 Kings, Nehemiah and Esther. Work from the PubHub root. All output is private proof material.

- In readings.txt each @ line starts a book. Each subsequent row has two verse references, paired labels, one discussion prompt and a response. Select whole verses. Keep the question answerable from the passages or explicitly point back to the whole chapter.
- In routes.txt each book has two colours, an image description, four reading stages and two cross-chapter comparisons. Each stage starts at its first chapter.
- build.py pins the local AI-Eden CUV file and checks merged positions. Check changed Scripture against a source before changing the pin. The single recorded emendation is isolated to the reader.
- guides.py replaces both passages with a diagram and writing space. Keep the comparison in text so it remains accessible without the connecting line. The HTML notes are temporary and print locally. Each field allows 64 characters. The supplied PDFs have blank lines.
- print.cjs checks overflow at 320, 390 and 1024 CSS pixels and uses local Chrome for tagged PDFs. Use macOS Songti TC and PingFang TC for the reviewed layout. Set CHROME to change browser binary. Install Playwright for Node or use NODE_PATH with an existing copy. Verification requires Python 3 with PyMuPDF, Poppler pdffonts and pdfinfo.
- Run Python with assertions enabled. Use an unused output directory to avoid replacing another proof. Neither preflight nor the workbook generator publishes any file.

~~~sh
S=scripts/cuv-readers
O=$(mktemp -d)
python3 -B "$S/build.py" ../ai-eden/data/cuv.json "$O/readers"
python3 -B "$S/guides.py" "$O/readers" "$O/guides"
node "$S/print.cjs" "$O/readers"
node "$S/print.cjs" "$O/guides"
python3 -B "$S/verify.py" "$O/readers" --proofs
python3 -B "$S/verify.py" "$O/guides" "$O/readers" --proofs
node "$S/test-notes.cjs" "$O/guides" "$O/note-test.pdf"
python3 -B "$S/preflight.py" ../ai-eden "$O/readers"
python3 -B "$S/preflight.py" ../ai-eden "$O/guides"
python3 -B "$S/links.py" "$O/readers"
~~~

The last script checks public chapter URLs using curl. Confirm all returned titles and selected prefixes before reporting success. Preflight uses the installed AI-Eden dry-run uploader and a disposable copy of the origin/main catalog. The import simulation uses synthetic test URLs only inside that copy. Its output contains proposed metadata without deployable links. Never use proof PDFs or simulation results as release files. After approval, replace review notices with the approved edition credit, rebuild and repeat QA on the exact release bytes. Follow publish-bible-book for the authorized shelf workflow.
