from PIL import Image, ImageFile
from datetime import datetime
from pathlib import Path, PosixPath, WindowsPath

suitable_image_extensions = ('.jpeg', '.jpg', '.png', '.gif', '.webp')

def save_pdf(out_path: str | Path, images: list[ImageFile.ImageFile]):
    # Images with transparency (such as PNGs in RGBA mode)
    # must be converted to RGB first to prevent errors.
    images_RGB: list[ImageFile.ImageFile] = []
    for image in images:
        if image.mode in ("RGBA", "P"):
            images_RGB.append(image.convert("RGB"))
        else:
            images_RGB.append(image)
    try:
        images_RGB[0].save(out_path, 'PDF', dpi=(300, 300), save_all=True, append_images=images_RGB[1:])
    except IndexError:
        print("Error: No files to convert.")

def make_out_name(override="") -> str:
    date_time = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_name = f"{date_time}{override}.pdf"
    return out_name

def make_out_path(output) -> PosixPath | WindowsPath:
    output_p = Path(output).resolve()
    if output_p.is_dir():
        out_path = output_p / make_out_name()
        override_counter = 0
        while out_path.is_file():
            out_path = output_p / make_out_name(f"_{override_counter}")
            override_counter += 1
        return out_path
    else:
        return output_p

def make_list_of_images(path: Path | str) -> list[ImageFile.ImageFile]:
    if type(path) in (Path, PosixPath, WindowsPath):
        files = sorted(path.iterdir(), key=lambda p: p.name.lower())
    elif type(path) == str:
        files = [Path(file.strip()).resolve() for file in path.split(',')]
    try:
        images = []
        for file in files:
            print(file.name)
            if file.name.endswith(suitable_image_extensions):
                image = Image.open(file)
                images.append(image)
    except Exception as ex:
        print("Error: ", ex, '\n', "Unexpectable format or smth idk", sep='')
    return images
        
def resize_images(raw_images: list[ImageFile.ImageFile]) -> list[Image.Image]:
    resized_images: list[ImageFile.ImageFile] = []
    target_width = raw_images[0].width
    for img in raw_images:
        if img.width != target_width:
            aspect_ratio = img.height / img.width
            new_height = int(aspect_ratio * target_width)
            img = img.resize((target_width, new_height), Image.Resampling.LANCZOS)
        resized_images.append(img)
    return resized_images
    
def main(out_path: Path | str, images:list[ImageFile.ImageFile]):
    save_pdf(out_path, images)

if __name__ == "__main__":
    main()
