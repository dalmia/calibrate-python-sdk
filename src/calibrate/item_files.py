"""Put a file from your computer inside a message of an annotation item.

Handwritten, not generated. Listed in .fernignore so `fern generate` leaves it
in place.

The API takes the file itself inside the message, as a `data:` address with
the file in base64. `item_file` reads the file and builds that for you.

    from calibrate import Calibrate
    from calibrate.item_files import item_file

    client = Calibrate(api_key="sk_...")
    client.annotation_tasks.add_items(
        task_uuid="...",
        items=[{
            "payload": {
                "name": "rash-1",
                "transcript": [
                    {"role": "user", "content": "She has had this since yesterday", "file": item_file("rash.jpg")},
                    {"role": "assistant", "content": "Please take her to a doctor today."},
                ],
            },
        }],
    )
"""

import base64
from pathlib import Path
from typing import Dict, Union

MAX_FILE_BYTES = 25 * 1024 * 1024

# The files a message can show, by file ending. The same list the API accepts.
FILE_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
    ".mp3": "audio/mpeg",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
    ".oga": "audio/ogg",
    ".opus": "audio/ogg",
    ".weba": "audio/webm",
}


def item_file(path: Union[str, Path]) -> Dict[str, str]:
    """The `file` of a message, read from an image, video or voice note on your computer."""
    path = Path(path)
    mime = FILE_TYPES.get(path.suffix.lower())
    if mime is None:
        raise ValueError(f"{path.name} must end in one of: {', '.join(FILE_TYPES)}")
    data = path.read_bytes()
    if not data:
        raise ValueError(f"{path.name} is empty")
    if len(data) > MAX_FILE_BYTES:
        raise ValueError(f"{path.name} is larger than 25 MB")
    return {"data": f"data:{mime};base64,{base64.b64encode(data).decode()}"}
