'''
we are going to create qr code for urls by which we can directly go to the url by just scanning the qr code
'''
import qrcode
url=input("enter the url:\n")
filename=input("enter the file name:")
if not(filename.endswith(".png")):
    filename=filename + ".png"
img=qrcode.make(url)
img.save(filename)