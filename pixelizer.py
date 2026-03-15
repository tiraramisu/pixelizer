from PIL import Image, ImageOps
import math

newImg = Image.open("./example/test.JPG")

print(newImg.format, newImg.size, newImg.mode)

with newImg as im:
    orig=im.size
    size = (math.floor((orig[0] * 0.05)), math.floor((orig[1] * 0.05)))
    small = ImageOps.contain(im, size, 0)
    big = ImageOps.contain(small, orig, 0)
    big.save("./example/test_edit.png")
    
