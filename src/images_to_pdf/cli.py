import typer
from typing import Annotated
from images_to_pdf.main import *

main_command_files_help = '''
Pass a string that contains relitive paths to images
separated by COMMA or COMMA and WHITESPACE: -f "image1.png, image2.jpeg, image3.gif"'''
main_command_resize_help = '''
make all images (pages) the same width'''
main_command_verbose_help = '''
increase verbosity'''


app = typer.Typer()

@app.command()
def main_command(path: Annotated[str, typer.Argument()] = ".", 
                 output: Annotated[str, typer.Option("--output", "-o")] = ".", 
                 images: Annotated[str, typer.Option("--files", "-f", help=main_command_files_help)] = None,
                 do_resize: Annotated[bool, typer.Option("--resize", "-s", help=main_command_resize_help)] = False,
                 verbose:  Annotated[bool, typer.Option("--verbose", "-v", help=main_command_verbose_help)] = False):
    
    path = Path.cwd() if path == "." else Path(path)
    out_path = make_out_path(output) #if out_path == "." else out_path
    images = make_list_of_images(images) if images else make_list_of_images(path)
    images_v = images
    images = resize_images(images) if do_resize else images
    main(out_path, images)

    if verbose:
        print("CONVERTED:")
        for img in images_v:
            print(img.filename)
        print("TO:")
        print(out_path)

if __name__ == "__main__":
    app()
