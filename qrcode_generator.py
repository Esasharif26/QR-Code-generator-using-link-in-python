import qrcode
input("enter the name of qr code you want to save as:")
url=input("enter the url:").strip()
file_path="C:\\Users\\pc\\OneDrive\\Documents\\Desktop\\qrcode.png"
qr = qrcode.QRCode(version=1,box_size=10,border=5)
qr.add_data(url)
img=qr.make_image(fill_color="black",back_color="white")
img.save(file_path)
