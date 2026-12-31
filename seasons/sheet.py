import sys
from PIL import Image
L=sys.argv[2:]; w=int(sys.argv[1]); h=w*16//9; o=Image.new('RGB',(w*len(L),h)); [o.paste(Image.open(f'preview/{int(i):04d}.jpg').resize((w,h)),(w*k,0)) for k,i in enumerate(L)]; o.save('preview/sheet.jpg',quality=93)
