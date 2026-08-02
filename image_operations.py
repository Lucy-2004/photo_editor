from PIL import Image
import os

def open_image(image):
    path_join = os.path.join("images", image)
    im = Image.open(path_join)
    return im

def show_image(image):
    im = image.show()
    return im

get_image_input = input("Type in an image name: ")
o = open_image(get_image_input)
show_image(o)