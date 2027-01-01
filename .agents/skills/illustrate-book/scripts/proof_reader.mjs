/** Check a final reader PDF with the same PDF.js installation AI-Eden uses. */
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createRequire } from 'node:module'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const args = process.argv.slice(2)
if (args.includes('--help') || ![2, 4].includes(args.length)) {
  console.log('Usage: node proof_reader.mjs AI_EDEN_DIR BOOK.pdf [PICTURE_INDEX_PAGE EXPECTED_LINKS]')
  console.log('Use physical pages counting from 1. For an index, expect one link per study, a visible bookmark and a return link.')
  process.exit(args.includes('--help') ? 0 : 2)
}
const [site, file, indexArg, countArg] = args
const index = Number(indexArg)
const count = Number(countArg)
const requireFromSite = createRequire(resolve(site, 'package.json'))
const modulePath = requireFromSite.resolve('pdfjs-dist/legacy/build/pdf.mjs')
const { getDocument, version } = await import(pathToFileURL(modulePath).href)
const task = getDocument({ data: new Uint8Array(await readFile(file)), isEvalSupported: false, useSystemFonts: true })
try {
  const pdf = await task.promise
  const pageOf = async (dest, context) => {
    const explicit = typeof dest === 'string' ? await pdf.getDestination(dest) : dest
    assert(Array.isArray(explicit) && explicit[0], 'Unresolved destination at ' + context)
    const page = 1 + await pdf.getPageIndex(explicit[0])
    assert(page >= 1 && page <= pdf.numPages, 'Page out of range at ' + context)
    return page
  }
  // Mirror readOutline in components/bible-studies/pdf-viewer.tsx (two levels).
  const outline = (await pdf.getOutline() ?? []).flatMap(item => [item, ...(item.items ?? [])])
  assert(outline.length, 'No reader bookmarks')
  const pages = await Promise.all(outline.map(item => pageOf(item.dest, item.title)))
  const links = async n => {
    const annotations = await (await pdf.getPage(n)).getAnnotations()
    return Promise.all(annotations.filter(a => a.dest != null).map(a => pageOf(a.dest, 'page ' + n)))
  }
  const check = new Set([1, pdf.numPages])
  if (indexArg !== undefined) {
    assert(Number.isInteger(index) && index > 0 && index <= pdf.numPages, 'Invalid physical index page')
    assert(Number.isInteger(count) && count > 0, 'Expected link count must be positive')
    check.add(index)
    const studies = await links(index)
    assert.equal(studies.length, count, 'Internal link count on picture index')
    assert.equal(new Set(studies).size, count, 'Distinct study destinations')
    for (const n of studies) {
      assert(n !== index && pages.includes(n), 'No separate reader bookmark for study on page ' + n)
      assert((await links(n)).includes(index), 'Missing return link on page ' + n)
      check.add(n)
    }
  }
  for (const n of check) {
    const page = await pdf.getPage(n)
    assert((await page.getOperatorList()).fnArray.length, 'Empty drawing instructions on page ' + n)
    page.cleanup()
  }
  console.log({ file, version, pages: pdf.numPages, bookmarks: pages.length, roundTrips: countArg ? count : 'unchecked' })
} finally {
  await task.destroy()
}
