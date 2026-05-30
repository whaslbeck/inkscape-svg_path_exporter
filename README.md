# SVG Path Explorer - Inkscape Extension

**SVG Path Explorer** is an Inkscape extension for exporting the currently selected SVG path to different text-based coordinate formats, such as **OpenSCAD**, **C**, or **Python**.

The extension is intended for developers, makers, and CAD/CAM workflows that need precise path coordinates from Inkscape for further processing.

---

## Features

- Export the **currently selected path**
- Supported output formats:
  - OpenSCAD `polygon()`
  - C array (`float points[][2]`)
  - Python array (`[(x, y), ...]`)
- Configurable options via GUI:
  - Unit:
    - Original SVG units
    - Millimeters
    - Inches
  - Origin transformation:
    - unchanged
    - left/bottom (bounding box)
    - centered
- Output directly in the Inkscape dialog for copy and paste

---

## Requirements

- Inkscape **>= 1.2**
- Python 3 (bundled with Inkscape)
- No additional Python dependencies

Tested with:
- Inkscape 1.3 (macOS)
- Inkscape 1.2+ (Linux)

---

## Installation

### User-local installation (recommended)

1. Copy the files
   - `svg_path_exporter.py`
   - `svg_path_exporter.inx`

   to:

   ```text
   ~/.config/inkscape/extensions/
   ```

   macOS:
   ```text
   ~/Library/Application Support/org.inkscape.Inkscape/config/inkscape/extensions/
   ```

2. Restart **Inkscape**
3. The extension will appear under:

   ```text
   Extensions -> Export -> SVG Path Explorer
   ```

---

## Usage

1. Select a **path** in Inkscape
   - If needed, convert the object to a path first: `Path -> Object to Path`
2. Open `Extensions -> Export -> SVG Path Explorer`
3. In the options dialog:
   - Choose the output format
   - Select the unit
   - Select the origin transformation
4. Confirm
5. Copy the result from the dialog and use it in your target workflow

---

## Notes and Limitations

- Only **paths** are processed; rectangles, circles, groups, and other object types are not supported directly
- Curves (Bezier segments) are currently handled **only by their endpoints**
  No flattening or segment subdivision is performed
- Transformations such as scaling and rotation are applied correctly
- Closed paths are exported as closed polygons

---

## Debugging

If the extension does not start or no dialog appears:

- Start **Inkscape from the terminal**, for example:

  ```bash
  inkscape
  ```

- Python tracebacks will then be shown directly in the terminal
- Common causes:
  - missing `gui-text` in the `.inx` file
  - syntax error in the `.py` file
  - no path selected

---

## License

MIT License
