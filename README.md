# Freeze
> Terminal window style Generator

A minimal Python script that wraps any terminal screenshot into a macOS-style window with a drop shadow and rounded corners.

From this 

![alt text](images/tst.png)

To this

![alt text](images/tst_mac.png)


## Features
* **Mac-style Header:** Adds the classic Red/Yellow/Green window controls.
* **Drop Shadow:** Adds a soft, semi-transparent shadow to the bottom right.
* **Rounded Corners:** Smooths the edges of the window.
* **Transparency Support:** The final output is a PNG with a transparent background.

## Prerequisites
* Python 3.x
* pip (Python package installer)

## Installation

1.  Clone or download this repository.
2.  Install the required dependency:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Take a screenshot of your terminal (or any code block).
2.  Run the script with the path to your screenshot:
    ```bash
    python main.py your_screenshot.png
    ```
3.  The output will be saved as `mac_terminal_output.png` by default.

### Command Line Options

| Option | Description | Default |
| :--- | :--- | :--- |
| `input_files` | Path(s) to the input screenshot file(s). | Required |
| `-o`, `--output` | Specific output filename (only valid for single input file). | `None` |
| `--output-dir` | Directory to save output files. | Same as input |
| `--suffix` | Suffix to append to output filename (batch mode). | `_mac` |
| `--padding` | Padding around the screenshot inside the window. | `0` |
| `--bg-color` | Window background color as R,G,B (e.g., `50,50,50`). | `25,25,25` |
| `--title-bar-height` | Height of the title bar. | `35` |
| `--shadow-blur` | Radius of the shadow blur. | `20` |
| `--shadow-offset` | Offset of the shadow. | `10` |
| `--corner-radius` | Radius of the window corners. | `10` |
| `--create-demo` | Generate a `dummy_screenshot.png` for testing. | `False` |

### Examples

**Basic Usage (Single File):**
```bash
python main.py screenshot.png
```
*Output: `screenshot_mac.png`*

**Specify Output Filename (Single File):**
```bash
python main.py screenshot.png -o my_cool_terminal.png
```

**Batch Processing (Multiple Files):**
```bash
python main.py screen1.png screen2.png screen3.png
```
*Outputs: `screen1_mac.png`, `screen2_mac.png`, `screen3_mac.png`*

**Batch Processing with Custom Directory and Suffix:**
```bash
python main.py *.png --output-dir processed --suffix _styled
```
*Outputs: `processed/screen1_styled.png`, etc.*

**Add Padding and Change Background Color:**
```bash
python main.py screenshot.png --padding 20 --bg-color "40,44,52"
```

**Generate Demo Screenshot:**
```bash
python main.py --create-demo
```
