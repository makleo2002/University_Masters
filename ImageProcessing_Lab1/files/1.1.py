from PIL import Image

image = Image.open("../testfile.jpeg")
new_size = (250, 300)
res = image.resize(new_size, Image.Resampling.LANCZOS)
res.show()