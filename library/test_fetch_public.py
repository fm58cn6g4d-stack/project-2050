#!/usr/bin/env python3
"""Tests for library/fetch_public.py's Excel readers (.xlsx, and legacy .xls as IRS Statistics of Income publishes):
cells land under their own column headers."""
import importlib.util
import struct
import unittest
import zipfile
from io import BytesIO
from pathlib import Path

spec = importlib.util.spec_from_file_location('fetch_public', Path(__file__).resolve().parent / 'fetch_public.py')
fp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fp)

M = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'


def workbook(sheet_rows):
    """A minimal .xlsx with inline strings; sheet_rows is a list of rows of (ref, value) pairs."""
    def cell(ref, v):
        if isinstance(v, str):
            return f'<c r="{ref}" t="inlineStr"><is><t>{v}</t></is></c>'
        return f'<c r="{ref}"><v>{v}</v></c>'
    rows = ''.join(f'<row r="{i}">' + ''.join(cell(r, v) for r, v in row) + '</row>'
                   for i, row in enumerate(sheet_rows, start=1))
    buf = BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        z.writestr('xl/workbook.xml', f'<workbook xmlns="{M}" xmlns:r="{R}"><sheets>'
                                      f'<sheet name="Data" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels',
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
        z.writestr('xl/worksheets/sheet1.xml', f'<worksheet xmlns="{M}"><sheetData>{rows}</sheetData></worksheet>')
    return buf.getvalue()


class XlsxText(unittest.TestCase):
    def test_sparse_row_keeps_columns(self):
        data = workbook([
            [('A1', 'program'), ('B1', 'units'), ('C1', 'pct_black'), ('D1', 'pct_white')],
            [('A2', 'Vouchers'), ('B2', 100), ('C2', 48), ('D2', 30)],
            [('A3', 'Public Housing'), ('C3', 42), ('D3', 29)],  # B3 empty and omitted
        ])
        lines = fp.xlsx_text(data).splitlines()
        self.assertIn('Public Housing | pct_black = 42', lines)
        self.assertIn('Public Housing | pct_white = 29', lines)
        self.assertIn('Public Housing | units = ', lines)
        self.assertIn('Vouchers | units = 100', lines)

    def test_detection(self):
        self.assertTrue(fp.is_xlsx(workbook([[('A1', 'x')]])))
        other = BytesIO()
        with zipfile.ZipFile(other, 'w') as z:
            z.writestr('word/document.xml', '<x/>')
        self.assertFalse(fp.is_xlsx(other.getvalue()))
        self.assertFalse(fp.is_xlsx(b'%PDF-1.7'))

    def test_column_letters(self):
        self.assertEqual([fp.column_index(c) for c in ('A', 'Z', 'AA', 'BV')], [0, 25, 26, 73])


def rec(rt, body):
    return struct.pack('<HH', rt, len(body)) + body


def xls(cells_records, sst_segments, sheet='TBL'):
    """A minimal BIFF8 workbook in an OLE2 container: one worksheet. sst_segments: the SST body split into the record
    and its CONTINUE records, as bytes; cells_records: the worksheet's cell records, as bytes."""
    bof = lambda dt: rec(0x0809, struct.pack('<HH', 0x0600, dt) + bytes(12))   # noqa: E731
    name = sheet.encode('latin-1')
    def globals_(pos):
        bs = rec(0x0085, struct.pack('<IBB', pos, 0, 0) + bytes([len(name), 0]) + name)
        sst = rec(0x00FC, sst_segments[0]) + b''.join(rec(0x003C, c) for c in sst_segments[1:])
        return bof(5) + bs + sst + rec(0x000A, b'')
    pos = len(globals_(0))
    wb = globals_(pos) + bof(0x10) + cells_records + rec(0x000A, b'')
    wb += bytes(max(0, 4096 - len(wb)) + (-len(wb)) % 512)   # a regular stream (not the mini stream), whole sectors
    n = len(wb) // 512
    fat = [0xFFFFFFFD, 0xFFFFFFFE] + [3 + i if i < n - 1 else 0xFFFFFFFE for i in range(n)]
    fat_sector = struct.pack('<128I', *(fat + [0xFFFFFFFF] * (128 - len(fat))))
    def entry(nm, kind, start, size):
        u = (nm + '\0').encode('utf-16-le')
        return u.ljust(64, b'\0') + struct.pack('<HBB', len(u), kind, 1) + struct.pack('<III', 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF) \
            + bytes(16) + bytes(4) + bytes(16) + struct.pack('<III', start, size, 0)
    dirs = (entry('Root Entry', 5, 0xFFFFFFFE, 0) + entry('Workbook', 2, 2, len(wb))).ljust(512, b'\0')
    head = fp.CFB_MAGIC + bytes(16) + struct.pack('<HHHHH', 0x3E, 3, 0xFFFE, 9, 6) + bytes(10) \
        + struct.pack('<IIIIIIII', 1, 1, 0, 4096, 0xFFFFFFFE, 0, 0xFFFFFFFE, 0) + struct.pack('<109I', 0, *[0xFFFFFFFF] * 108)
    return head + fat_sector + dirs + wb


def s8(text):   # an SST string, compressed (one byte a character)
    return struct.pack('<HB', len(text), 0) + text.encode('latin-1')


def cell(rt, r, c, body):
    return rec(rt, struct.pack('<HHH', r, c, 0) + body)


class XlsText(unittest.TestCase):
    def setUp(self):
        strings = ['Table 9. A test table', 'Size', 'All returns', 'Number', 'Amount', 'Taxable', 'Size of AGI',
                   '$1 under $5', '$5 or more', 'NOTE: a test.']
        # "Amount" is split across the SST record and a CONTINUE, which restarts with a flags byte: the rest in UTF-16
        body = struct.pack('<II', len(strings), len(strings)) + b''.join(s8(t) for t in strings[:4]) + struct.pack('<HB', 6, 0) + b'Amo'
        cont = bytes([1]) + 'unt'.encode('utf-16-le') + b''.join(s8(t) for t in strings[5:])
        rk_int = lambda n: ((n & 0x3FFFFFFF) << 2) | 2   # noqa: E731  (30-bit two's complement)
        cells = b''.join([
            cell(0x00FD, 0, 0, struct.pack('<I', 0)),
            cell(0x00FD, 1, 0, struct.pack('<I', 1)), cell(0x00FD, 1, 1, struct.pack('<I', 2)), cell(0x00FD, 1, 3, struct.pack('<I', 5)),
            cell(0x00FD, 2, 1, struct.pack('<I', 3)), cell(0x00FD, 2, 2, struct.pack('<I', 4)), cell(0x00FD, 2, 3, struct.pack('<I', 4)),
            cell(0x0203, 3, 1, struct.pack('<d', 1)), cell(0x0203, 3, 2, struct.pack('<d', 2)), cell(0x0203, 3, 3, struct.pack('<d', 3)),
            cell(0x00FD, 4, 0, struct.pack('<I', 6)),
            cell(0x00FD, 5, 0, struct.pack('<I', 7)), cell(0x0203, 5, 1, struct.pack('<d', 160602107)),
            cell(0x027E, 5, 2, struct.pack('<I', rk_int(250) | 1)),                      # RK: 250 / 100
            cell(0x0204, 5, 3, struct.pack('<HB', 3, 0) + b'[1]'),                        # LABEL
            cell(0x00FD, 6, 0, struct.pack('<I', 8)),
            rec(0x00BD, struct.pack('<HH', 6, 1) + struct.pack('<HI', 0, rk_int(7)) + struct.pack('<HI', 0, rk_int(-8)) + struct.pack('<H', 2)),
            cell(0x0006, 6, 3, bytes([0, 0, 0, 0, 0, 0, 0xFF, 0xFF]) + bytes(6)) + rec(0x0207, struct.pack('<HB', 1, 0) + b'x'),
            cell(0x00FD, 7, 0, struct.pack('<I', 9)),
            rec(0x00E5, struct.pack('<H', 2) + struct.pack('<HHHH', 0, 0, 0, 3) + struct.pack('<HHHH', 1, 1, 1, 2)),
        ])
        self.data = xls(cells, [body, cont])

    def test_detection(self):
        self.assertTrue(fp.is_xls(self.data))
        self.assertFalse(fp.is_xls(workbook([[('A1', 'x')]])))

    def test_cells_and_a_string_split_across_records(self):
        (name, cells, merged), = fp.xls_sheets(self.data)
        self.assertEqual(name, 'TBL')
        self.assertEqual(cells[(2, 2)], 'Amount')          # its last three characters came from the CONTINUE, in UTF-16
        self.assertEqual(cells[(5, 1)], '160602107')        # a NUMBER, written as an integer
        self.assertEqual(cells[(5, 2)], '2.5')              # an RK divided by 100
        self.assertEqual((cells[(6, 1)], cells[(6, 2)]), ('7', '-8'))   # MULRK, a negative RK integer
        self.assertEqual(cells[(6, 3)], 'x')                # a formula's text result
        self.assertEqual(merged, [(0, 0, 0, 3), (1, 1, 1, 2)])

    def test_headers_from_every_header_row_and_sections(self):
        lines = fp.xls_text(self.data).splitlines()
        self.assertIn('Table 9. A test table', lines)                       # a title merged across is not a header
        self.assertIn('Size of AGI > $1 under $5 | All returns / Number = 160602107', lines)
        self.assertIn('Size of AGI > $1 under $5 | All returns / Amount = 2.5', lines)   # the merged heading fills across
        self.assertIn('Size of AGI > $1 under $5 | Taxable / Amount = [1]', lines)
        self.assertIn('Size of AGI > $5 or more | Taxable / Amount = x', lines)
        self.assertIn('NOTE: a test.', lines)
        self.assertFalse(any('= 1' == l[-3:] and '/ 1' in l for l in lines))  # the column-number row is not a header

    def test_rk_numbers(self):
        self.assertEqual(fp._rk((5 << 2) | 2), 5)
        self.assertEqual(fp._rk(((-3) & 0x3FFFFFFF) << 2 | 2), -3)
        hi = struct.unpack('<I', struct.pack('<d', 1.5)[4:])[0]   # a double whose low 32 bits are zero
        self.assertEqual(fp._rk(hi), 1.5)


if __name__ == '__main__':
    unittest.main()
