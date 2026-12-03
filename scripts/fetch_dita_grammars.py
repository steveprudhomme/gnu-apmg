"""Fetch pinned official OASIS DITA 1.3 grammars; never run downloaded code."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import hashlib
import io
from pathlib import Path
import stat
import urllib.request
from zipfile import ZipFile

URL='https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/dita-v1.3-os-part2-tech-content-grammars.zip'
SHA256='2189a73cdc8f1d10b9045418ad46c81c355eb52cad721116978a87a3006467dd'


def extract(data, output):
    if hashlib.sha256(data).hexdigest()!=SHA256:raise ValueError('Unexpected OASIS archive hash')
    output=Path(output).resolve()
    if output.exists() or any((p/'.git').exists() for p in (output,*output.parents)):
        raise ValueError('Use a new directory outside Git')
    with ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            target=(output/member.filename).resolve()
            if not target.is_relative_to(output) or stat.S_ISLNK(member.external_attr>>16):
                raise ValueError('Unsafe archive path')
        if sum(i.file_size for i in archive.infolist())>50_000_000:raise ValueError('Archive too large')
        output.mkdir(parents=True,exist_ok=False)
        archive.extractall(output)
    return output/'tech-content-grammars'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    try:
        with urllib.request.urlopen(URL,timeout=60) as response:data=response.read(10_000_001)
        if len(data)>10_000_000:raise ValueError('Download too large')
        print(extract(data,args.output))
    except (OSError,ValueError) as error:parser.exit(1,f'Téléchargement refusé / Download refused: {error}\n')


if __name__=='__main__':main()
