# python3 sheet.py <columns> <frames...> : preview/ -> sheet.jpg
import sys; from PIL import Image
c=int(sys.argv[1]); L=[Image.open(f'preview/{int(n):04d}.jpg') for n in sys.argv[2:]]; w,h=L[0].size; s=Image.new('RGB',(w*c,h*-(-len(L)//c)))
for i,m in enumerate(L): s.paste(m.resize((w,h)),(i%c*w,i//c*h))
s.save('sheet.jpg')
