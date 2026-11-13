# Bundled fonts

Fonts are loaded **by file path** from this folder by `../rr.sty`, so reports
compile on any machine without installing fonts system-wide.

| File | Family | Use | License |
|---|---|---|---|
| `THSarabunNew.ttf`, `-Bold`, `-Italic`, `-BoldItalic` | TH Sarabun New v1.35 (2011) | Main text, Thai + Latin | GPL v2+ with font exception (see below) |
| `DejaVuSansMono.ttf`, `-Bold`, `-Oblique`, `-BoldOblique` | DejaVu Sans Mono 2.37 | Code (Latin part) | Bitstream Vera / DejaVu free license (`LICENSE-DejaVu.txt`) |

## TH Sarabun New

- Designer: Suppakit Chalermlarp; Copyright (c) 2010-2011 Software Industry
  Promotion Agency (SIPA). One of the 13 national fonts (ฟอนต์แห่งชาติ),
  standard font for Thai government documents.
- License (embedded in the font's `name` table, ID 13): GNU General Public
  License v2 or later, **with the font exception**: embedding the font in a
  document does not make the document GPL. Full GPL text: `LICENSE-GPL-2.txt`.
- Source of these exact files: the original unmodified SIPA TTFs (version 1.35,
  with GSUB/GPOS Thai mark positioning intact), obtained from the npm package
  `pdfmake-thaifont-2@0.2.0` (`fonts/ThaiFonts/`), since SIPA/DIP download pages
  were not reachable from the build sandbox. `THSarabunNew Bold.ttf` was renamed
  to `THSarabunNew-Bold.ttf`; no other changes. Checksums: `SHA256SUMS`.

## DejaVu Sans Mono

Copied from Debian/Ubuntu `fonts-dejavu-core`. DejaVu Sans Mono has no Thai
glyphs, so `rr.sty` switches Thai characters inside code to TH Sarabun New
automatically (XeTeX inter-character tokens).
