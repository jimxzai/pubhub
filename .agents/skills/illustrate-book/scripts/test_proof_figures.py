"""Run with Python and PyMuPDF. No network or existing book files needed."""
import tempfile
import unittest
from pathlib import Path

import pymupdf as pdf
from proof_figures import inspect, sheet


class PictureIndexTest(unittest.TestCase):
    def make_book(self, swap=False, back=True):
        doc = pdf.open()
        self.addCleanup(doc.close)
        for _ in range(3):
            doc.new_page()
        for i in range(2):
            pixels = pdf.Pixmap(pdf.csRGB, pdf.IRect(0, 0, 120, 120))
            pixels.clear_with(40 + 100*i)
            doc[i+1].insert_image(pdf.Rect(30,30,150,150),pixmap=pixels)
            tile = pdf.Rect(50+i*90, 20, 100+i*90, 70)
            doc[0].insert_image(tile,pixmap=pixels)
            doc[0].insert_link({'kind':pdf.LINK_GOTO,'page':2-i if swap else i+1,'from':tile})
            if back:
                doc[i+1].insert_link({'kind':pdf.LINK_GOTO,'page':0,'from':pdf.Rect(10,5,60,22)})
        result = pdf.open(stream=doc.tobytes(),filetype='pdf')
        self.addCleanup(result.close)
        return result

    def test_round_trip_and_resolution(self):
        result = inspect(self.make_book(), 1, 2, 100, True)
        self.assertEqual(result['errors'], [])
        self.assertEqual(result['thumbnail_targets'], [2,3])
        self.assertEqual(result['distinct_rasters'], 2)
        self.assertEqual(len(result['review']), 2)

    def test_swapped_targets_detected(self):
        self.assertEqual(len(inspect(self.make_book(swap=True), 1, 2)['errors']), 2)

    def test_missing_returns_detected(self):
        self.assertEqual(len(inspect(self.make_book(back=False), 1, 2, returns=True)['errors']), 2)

    def test_new_sheet_only(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'proof.pdf'
            sheet(self.make_book(),[1,2,3],path)
            with pdf.open(path) as proof:
                self.assertEqual(len(proof), 1)
            with self.assertRaises(FileExistsError):
                sheet(self.make_book(),[1],path)


if __name__ == '__main__':
    unittest.main()
