# Public PDF review · 30 December 2026

**Release decision for AI-Eden — hold all ten updates.** This review covers the eight illustrated history PDFs, John 4.0 and the consolidated Luke proof. No private correspondence was available. The PubHub project, local AI-Eden project and their release records did not establish clearance for these revisions. A previous public edition, a successful build or a notice printed in the PDF cannot establish a grant for a new edition.

## Eight history books

The [Lockman quotation policy](https://www.lockman.org/permission-to-quote-copyright-trademark-information/) excludes a complete Bible book from standard NASB quotation permission. It also sets limits on the quotation count, proportion of the work and electronic retrieval, with an edition-specific credit. Confirm coverage of public PDF downloads and any collection-level storage separately. See the [permission request form](https://www.lockman.org/permission-to-quote-request-form/).

| Candidate | Main NASB markers | Positions covered / reference positions | Decision before publication |
|---|---:|---:|---|
| Joshua | 657 | 657 / 658 | English jumps from 21:9 to 21:11 on PDF page 233. Resolve [21:10](https://search.biblegateway.com/passage/?search=Joshua+21%3A9-Joshua+21%3A19&version=NASB1995) against the assigned edition and ask about full-book use. |
| Judges | 104 | 116 / 618 | Selected passages. Check repeated and unmarked quotations, percentage and other rights. |
| Ruth | 85 | 85 / 85 | Full coverage. Obtain explicit permission or prepare a separately reviewed selection. |
| 1 Samuel | 810 | 810 / 810 | Full coverage. Check NASB and the distinct RCUV edition credited on PDF page 9. |
| 1 Kings | 707 | 707 / 816 | Selected passages. Check repeated and unmarked quotations, percentage and other rights. |
| 2 Kings | 719 | 719 / 719 | Full coverage. Resolve full-book permission. |
| Nehemiah | 406 | 406 / 406 | Full coverage. Resolve full-book permission. |
| Esther | 167 | 167 / 167 | Full coverage. Resolve full-book permission. |

[Eight PDF hashes and page locators](history-scan.tsv) identify each file. For each marked English passage in the source, the scan found its normalized letter sequence in the candidate PDF, allowing page headers. Ranges expand to distinct chapter and verse positions. The comparison index is AI-Eden’s local CUV chapter map. Its Joshua 21:10 entry is a placeholder. The English NASB has a distinct verse there. Coverage is a screening signal. It cannot certify that each verse is complete, authenticate an edition or establish the share of each work occupied by quotations. Mention counts do not identify direct quotations. Check the actual words on each page, including commentary, hymns, translations, class material, illustration provenance and credits. Page references are one-based PDF positions.

## Gospel proofs

- [John](john-proof.json) retains 328 pages, 395 internal destinations and 23 chapter links. The selected-excerpt disclosure appears in the PDF. The final TeX pass is clean. John 19 now identifies [B150401](https://www.gty.org/blogs/print/B150401/the-seven-last-sayings-of-christ-a-plea-for-relief-and-a-proclamation-of-victory) as a summary. The edition behind the Morgan material remains unknown. The [catalog](https://openlibrary.org/authors/OL215594A/Morgan_G._Campbell?layout=grid) gives 1933 for the title. The earlier blanket 1909 attribution has been removed. Confirm actual edition and locators before asserting rights.
- [Luke](luke-proof.json) retains 288 pages and 41 internal destinations. All 24 lesson links were corrected. The rendered text matches the prior proof after whitespace normalization. Its [inventory](../../../books/bible/gospel-of-luke/citation-inventory.tsv) now includes all 24 opening hymns and 33 later headings, including the previously missed title beginning with an apostrophe in chapter 22.
- Both PDFs rendered at low resolution on every page. Visual review sampled covers, copyright pages, chapter spreads and John’s changed pages. The 47 Scripture sections matched their previous source text. All [45 distinct URLs](routes.json) returned successful responses containing NASB1995. This tests routing, not variant readings or licensing. John’s HTML and EPUB contain the 23 corrected chapter links. All 23 picture links and returns and all 26 main PNG descriptions passed. Pandoc warned about the zh-TW translation of the Abstract label. Physical, assistive technology and independent editorial reviews remain open.
- The [Gospel source locators](gospel-locators.tsv) list the primary English markers, opening hymns, later hymn headings and detected commentary quotation lines. John has 131 main NASB markers. Luke has 140, expanding to 191 verse occurrences. Count all additional uses before applying any publisher threshold. Direct English quotation scanning found 21 MacArthur lines in John including 04b line 128 outside the normal heading, and 65 in Luke. Luke also has 86 Morgan lines. A line can contain more than one passage. The scan does not certify every attribution or translated quotation.
- The [Grace to You policy](https://www.gty.org/about?tab=copyright) distinguishes website reuse from publication in books. Ask specifically about distributed PDFs, excerpting and Chinese translation. Retain the answer or replace restricted text with independently written, sourced material. Review original hymn texts separately from translations. Obtain contributor consent for unpublished notes and confirm artwork provenance.

## Outstanding decisions

John’s [manifest](../../../books/bible/gospel-of-john/publication-manifest.json) has ten required records. The [checklist](../../../books/bible/gospel-of-john/RELEASE-CHECKLIST.md) contains build evidence. No approval was entered on anyone’s behalf. Luke’s [ledger](../../../books/bible/gospel-of-luke/rights-ledger.tsv) retains three holds and five review items. The edition links are fixed. The digital editor still needs to confirm the fallback or approve them as supplemental references. The [draft requests](requests.md) have not been sent. Keep responses and personal information in a private evidence store. Recheck the exact final hashes and run each book's release check before uploading.
