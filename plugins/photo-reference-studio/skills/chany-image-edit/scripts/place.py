#!/usr/bin/env python3
"""Place cut-out objects on a roomy gray canvas and write one mask per object.
The background is drawn later by an image model; the original object pixels are pasted back afterwards.

Usage: python3 place.py outdir --canvas 2880x1920 \
         --layer truck.png:truck_mask.png:135:390:keep \
         --layer pallet.png:pallet_mask.png:615:1003:relight
  --layer image:mask:x:y:mode   x,y = top-left position; mode keep = original as is,
                                relight = take the new background's broad lighting
  Later layers sit in front. A mask has the same size as its image; white = object.

Output: canvas.png, canvas.jpg (the one file to give the image model), layers.json, mask_N.png per layer.
layers.json names each mask by file name, so the folder can be moved or used from any directory.
Exit code 2 means a layer could not be used (wrong mode, unreadable file, empty mask).
A colon separates the fields, so pass paths without a drive-letter colon (use relative paths on Windows).
"""
import argparse, json, os, sys
from PIL import Image


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('outdir'); ap.add_argument('--canvas',default='2880x1920')
    ap.add_argument('--gray',type=int,default=128); ap.add_argument('--layer',action='append',required=True)
    a=ap.parse_args(); os.makedirs(a.outdir,exist_ok=True)
    W,H=map(int,a.canvas.split('x')); cv=Image.new('RGB',(W,H),(a.gray,)*3); info=[]
    for i,spec in enumerate(a.layer):
        try: img,msk,x,y,mode=spec.rsplit(':',4); x,y=int(x),int(y)
        except ValueError: print(f'layer {i}: expected image:mask:x:y:mode, got {spec}',file=sys.stderr); sys.exit(2)
        if mode not in ('keep','relight'): print(f'layer {i}: mode must be keep or relight, got {mode}',file=sys.stderr); sys.exit(2)
        im=Image.open(img).convert('RGB'); m=Image.open(msk).convert('L').resize(im.size).point(lambda v:255 if v>128 else 0)
        cv.paste(im,(x,y),m); full=Image.new('L',(W,H),0); full.paste(m,(x,y))
        bb=m.getbbox()
        if bb is None: print(f'layer {i}: the mask {msk} has no white area',file=sys.stderr); sys.exit(2)
        full.save(os.path.join(a.outdir,f'mask_{i}.png')); info.append({'mask':f'mask_{i}.png','mode':mode})
        print(f'layer {i} {os.path.basename(img)}: object spans x {x+bb[0]}~{x+bb[2]}, y {y+bb[1]}~{y+bb[3]} (ground line y={y+bb[3]})')
    cv.save(os.path.join(a.outdir,'canvas.png')); cv.save(os.path.join(a.outdir,'canvas.jpg'),quality=95)
    json.dump(info,open(os.path.join(a.outdir,'layers.json'),'w'),ensure_ascii=False,indent=1)


if __name__=='__main__':
    try: main()
    except (OSError, ValueError, ZeroDivisionError) as e:   # unreadable file, malformed argument: exit 2, never the "objects moved" code 1
        print(f'cannot use the inputs ({type(e).__name__}): {e}',file=sys.stderr); sys.exit(2)
