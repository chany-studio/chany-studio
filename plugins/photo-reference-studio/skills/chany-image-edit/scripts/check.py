#!/usr/bin/env python3
"""Build review images for a finished composite.

Usage: python3 check.py final.png review_dir [--zoom x0,y0,x1,y1 ...] [--step 80]
  grid.jpg    the image with a grid over it. Check by eye that pillars and door frames follow the
              vertical lines and that floor lines and shutters follow the horizontal lines.
  zoom_N.png  each requested region at full resolution (label text, seams, wheels).

Always open the results yourself and record what was seen and what was not.
Exit code 2 means a --zoom region is malformed or lies outside the image.
"""
import argparse, os, sys
from PIL import Image, ImageDraw


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('img'); ap.add_argument('outdir')
    ap.add_argument('--zoom',nargs='*',default=[]); ap.add_argument('--step',type=int,default=80)
    a=ap.parse_args(); os.makedirs(a.outdir,exist_ok=True)
    im=Image.open(a.img).convert('RGB'); W,H=im.size; s=1440/W
    g=im.resize((1440,round(H*s))); d=ImageDraw.Draw(g)
    for x in range(0,g.size[0],a.step): d.line([(x,0),(x,g.size[1])],fill=(0,255,255))
    for y in range(0,g.size[1],a.step): d.line([(0,y),(g.size[0],y)],fill=(0,255,255))
    g.save(os.path.join(a.outdir,'grid.jpg'),quality=90)
    for i,z in enumerate(a.zoom):
        try: box=tuple(map(int,z.split(',')))
        except ValueError: box=()
        if len(box)!=4 or not (0<=box[0]<box[2]<=W and 0<=box[1]<box[3]<=H):
            print(f'--zoom {z}: need x0,y0,x1,y1 inside the {W}x{H} image',file=sys.stderr); sys.exit(2)
        im.crop(box).save(os.path.join(a.outdir,f'zoom_{i}.png'))
    print('saved:',a.outdir)


if __name__=='__main__':
    try: main()
    except (OSError, ValueError, ZeroDivisionError) as e:   # unreadable file, malformed argument: exit 2, never the "objects moved" code 1
        print(f'cannot use the inputs ({type(e).__name__}): {e}',file=sys.stderr); sys.exit(2)
