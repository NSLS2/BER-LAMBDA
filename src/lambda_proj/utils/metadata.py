import io
import pandas as pd
from pathlib import Path
import zstandard as zstd
import fabio
import gemmi

def parse_metadata_spreadsheet(spreadsheet_path) -> dict[str, pd.DataFrame] | None:
    ss_path = Path(spreadsheet_path)
    if ss_path.exists() and ss_path.suffix == ".xlsx":
        dfs = pd.read_excel(ss_path, sheet_name=None)
        return dfs
    else:
        raise FileNotFoundError("File does not exist or is not an excel file")
        
def decompress_zst(file_path: str) -> bytes:
    with Path(file_path).open("rb") as fh:
        dctx = zstd.ZstdDecompressor()
        data = dctx.decompress(fh.read())

    return data

def open_cbf(data: bytes) -> fabio.fabioimage.FabioImage:
    cbf_stream = io.BytesIO(data)
    img = fabio.open(cbf_stream)
    return img

def get_cbf_metadata(data) -> fabio.fabioutils.OrderedDict:
    img = open_cbf(data)
    return img.header

def decompress_and_get_metadata(file_path: str) -> fabio.fabioutils.OrderedDict:
    return get_cbf_metadata(decompress_zst(file_path))    

def parse_cif(file_path: str):
    path = Path(file_path)
    if path.exists():
        return gemmi.cif.read_file(str(path))
