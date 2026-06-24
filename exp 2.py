import hashlib
import os
import tkinter as tk
from tkinter import filedialog, messagebox


def calculate_sha256(filename: str) -> str | None:
    if not os.path.isfile(filename):
        messagebox.showerror("Error", "File not found!")
        return None

    sha256 = hashlib.sha256()
    with open(filename, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def main() -> None:
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    filename = filedialog.askopenfilename(
        title="Select the file to verify",
        filetypes=[("All files", "*")],
    )
    if not filename:
        return

    original_hash = calculate_sha256(filename)
    if original_hash is None:
        return

    messagebox.showinfo("Original SHA-256 Hash", original_hash)

    messagebox.showinfo(
        "Modify File",
        "Modify the file slightly and save it, then click OK.",
    )

    modified_hash = calculate_sha256(filename)
    if modified_hash is None:
        return

    status = (
        "File is unchanged."
        if original_hash == modified_hash
        else "TAMPERING DETECTED!"
    )

    messagebox.showinfo(
        "Modified SHA-256 Hash",
        f"{modified_hash}\n\nFile Integrity Status: {status}",
    )


if __name__ == "__main__":
    main()
