import pyscreenshot as ImageGrab


def save_image():
    image = ImageGrab.grab()
    with open("screenshot.png", 'w') as filename:
        image.save(filename)


if __name__ == "__main__":
    save_image()