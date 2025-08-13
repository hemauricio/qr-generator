# QR Generator

Tool to create QR codes.

![qr_code](qr_code.png)

## Usage

### Installation

1. `poetry env activate`
2. `poetry install`
3. `poetry shell`

### Execution

`python main.py`

### Pre-requirements

You need to populate the `config.json` file with the following information:

`data`: "<DATA_TO_ENCODE>". e.g. "https://github.com/hemauricio"

`logo_path`: "<IF_WANTED_PATH_TO_LOGO_IMG_I>". e.g. "github-mark-white.png"

`dest_name`: "<DESTINATION_NAME>" e.g. "qr_code.png"
