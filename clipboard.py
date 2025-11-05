import win32clipboard

def get_clipboard_contents():
    try:
        win32clipboard.OpenClipboard()
        data = win32clipboard.GetClipboardData()
        win32clipboard.CloseClipboard()
        return data
    except Exception:
        return "Could not get clipboard contents."


def main():
    filename = "clipboard_contents.txt"
    with open(filename, 'a') as f:
        f.write(get_clipboard_contents())


if __name__ == "__main__":
    main()