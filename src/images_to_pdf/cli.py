import typer
from typing import Annotated
from images_to_pdf.main import *

main_command_files_help = '''
Pass a string that contains relitive paths to images
separated by COMMA or COMMA and WHITESPACE: -f "image1.png, image2.jpeg, image3.gif"'''

app = typer.Typer()

@app.command()
def main_command(path: Annotated[str, typer.Argument()] = ".", 
                 out_path: Annotated[str, typer.Option("--output", "-o")] = ".", 
                 images: Annotated[str, typer.Option("--files", "-f", help=main_command_files_help)] = None):
    
    path = Path.cwd() if path == "." else Path(path)
    out_path = make_out_path() if out_path == "." else out_path
    images = make_list_of_images(images) if images else make_list_of_images(path)
    main(path, out_path, images)  

if __name__ == "__main__":
    app()
