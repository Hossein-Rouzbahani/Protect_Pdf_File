import os 
import uuid 
import pathlib
import argparse
from rich import print
from typing import Tuple
from datetime import datetime

from pypdf import PdfReader
from pypdf import PdfWriter
from pypdf.constants import UserAccessPermissions

VERSION: str = "1.1"
USER_PASSWORD: str = ""
ALGORITHM: str = "AES-256-R5"
OWNER_PASSWORD: str = str(uuid.uuid4())


def validate_pdf_file_path(file_path: str) -> None:
    """Validate PDF file path"""
    
    if not os.path.exists(path=file_path):
        print(f"[-] The file '{file_path}' does not exist!\n")
        exit()

    if not os.path.isfile(path=file_path):
        print(f"[-] The file '{file_path}' does not exist!\n")
        exit()

    file_extension: str = pathlib.Path(file_path).suffix.lower()

    if file_extension != ".pdf":
        print(f"[-] The file '{file_path}' is not 'pdf' file!\n")
        exit()
        
        
def split_file_path(file_path: str) -> Tuple[str, str, str]:
    """Split file path"""

    directory, filename = os.path.split(p=file_path)
    name, extension = os.path.splitext(p=filename)

    return directory, name, extension


def create_target_pdf_file_path(source_pdf_file_path: str) -> str:
    """Create target PDF file path"""

    directory, name, extension = split_file_path(
        file_path=source_pdf_file_path,
    )

    target_filename: str = f"{name}_protected{extension}"
    result: str = os.path.join(directory, target_filename)

    return result


def protect_pdf_file(file_path: str) -> None:
    """Protect PDF file"""

    validate_pdf_file_path(
        file_path=file_path,
    )

    target_pdf_file_path: str = create_target_pdf_file_path(
        source_pdf_file_path=file_path,
    )

    reader = PdfReader(stream=file_path)
    writer = PdfWriter(fileobj=reader)

    utc_time: str = "+03'30'"
    time: str = datetime.now().strftime(
        format=f"D\072%Y%m%d%H%M%S{utc_time}",
    )

    text: str = "Hossein Rouzbahani"

    infos: dict = {
        "/ModDate": time,
        "/CreationDate": time,
        #
        "/Title": text,
        "/Author": text,
        "/Creator": text,
        "/Subject": text,
        "/Keywords": text,
        #
        "/CustomField_1": text,
        "/CustomField_2": text,
        #
        "/Producer": f"DT Protect PDF - Version: {VERSION}",
    }

    writer.add_metadata(infos=infos)

    permissions_flag: UserAccessPermissions = 0  
    
    writer.encrypt(
        use_128bit=True,
        algorithm=ALGORITHM,
        user_password=USER_PASSWORD,
        owner_password=OWNER_PASSWORD,
        permissions_flag=permissions_flag,
    )

    with open(file=target_pdf_file_path, mode="wb") as file:
        writer.write(stream=file)


def main() -> None:
    """Main of program"""

    os.system(command="cls" if os.name == "nt" else "clear")

    description: str = "You must specify the 'PDF' file path!"
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("file_path", help="'PDF' file path")
    args = parser.parse_args()

    source_pdf_file_path: str = args.file_path

    protect_pdf_file(file_path=source_pdf_file_path)

    print("Finished.\n")


if __name__ == "__main__":
    try:
        main()

    except Exception as e:
        print(f"[-] {e}\n")
