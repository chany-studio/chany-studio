#!/usr/bin/env python3
"""Paste the original object pixels back over the scene an image model redrew.
Lettering and labels stay exactly as photographed; only broad lighting follows the new scene.

Usage: python3 paste_back.py place_outdir generated.png final.png [--keep-strength 0.2] [--sigma 14] [--force]
  keep layers     original pixels, with the new lighting applied only by keep-strength
  relight layers  original detail x (broad brightness of the new scene / broad brightness of the original),
                  so text is unchanged while light direction and colour follow the scene

A generated image of another size is resized to the canvas when its shape matches (within 1%).
The script measures whether the model moved the objects. If the offset is not 0,0, or the shape does
not match, nothing is saved: the background was drawn around objects that are no longer there, so
regenerate instead. --force saves anyway, for inspection only.

Exit codes: 0 pasted and saved, 1 the objects moved (not saved), 2 the inputs could not be used.
"""
import argparse, json, os, sys, numpy as np
from PIL import Image, ImageFilter


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('placedir'); ap.add_argument('generated'); ap.add_argument('out')
    ap.add_argument('--keep-strength',type=float,default=0.2); ap.add_argument('--sigma',type=float,default=14); ap.add_argument('--force',action='store_true')
    a=ap.parse_args()
    comp=Image.open(os.path.join(a.placedir,'canvas.png')).convert('RGB'); W,H=comp.size
    R=Image.open(a.generated).convert('RGB')
    if abs(R.size[0]/R.size[1]-W/H)>0.01*W/H:
        print(f'the generated image is {R.size[0]}x{R.size[1]} but the canvas is {W}x{H}: the shapes differ, so objects cannot line up',file=sys.stderr)
        if not a.force: sys.exit(2)
    R=R.resize((W,H),Image.LANCZOS)
    C=np.array(comp).astype(float); Rn=np.array(R).astype(float)
    layers=json.load(open(os.path.join(a.placedir,'layers.json')))
    allm=np.zeros((H,W),bool)
    mpath=lambda L: L['mask'] if os.path.isabs(L['mask']) else os.path.join(a.placedir,os.path.basename(L['mask']))
    for L in layers: allm|=np.array(Image.open(mpath(L)).convert('L'))>128
    ys,xs=np.where(allm); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    g=lambda im:np.array(im.convert('L')).astype(float)
    ca,ra=g(comp)[y0:y1,x0:x1],g(R)
    best=min(((np.abs(ca-np.roll(np.roll(ra,dy,0),dx,1)[y0:y1,x0:x1]).mean(),dx,dy) for dx in range(-12,13,2) for dy in range(-12,13,2)))
    print(f'position offset: x {-best[1]}px y {-best[2]}px (must be 0,0)')
    moved=bool(best[1] or best[2])
    if moved and not a.force:
        print('the model moved the objects: nothing saved. Regenerate the background, or pass --force to save for inspection',file=sys.stderr); sys.exit(1)
    lowC=np.array(comp.filter(ImageFilter.GaussianBlur(a.sigma))).astype(float)+1
    lowR=np.array(R.filter(ImageFilter.GaussianBlur(a.sigma))).astype(float)+1
    ratio=lowR/lowC; out=Rn.copy()
    for L in layers:
        if L['mode'] not in ('relight','keep'): raise ValueError(f"layers.json: unknown mode {L['mode']!r} (relight or keep)")
    for L in layers:
        m=Image.open(mpath(L)).convert('L').point(lambda v:255 if v>128 else 0)
        m=np.array(m.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(2))).astype(float)/255
        if L['mode']=='relight': lit=C*np.clip(ratio,0.6,1.6)
        else: lit=C*(1+a.keep_strength*(np.clip(ratio,0.8,1.25)-1))
        out=out*(1-m[...,None])+np.clip(lit,0,255)*m[...,None]
        d=np.abs(Rn-C).mean(2)[m>0.5].mean(); print(f'{os.path.basename(L["mask"])} ({L["mode"]}): model changed the object by {d:.1f} (a high value means the model redrew it)')
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(a.out); print('saved',a.out)
    if moved: print('saved with --force although the objects moved: not a deliverable',file=sys.stderr); sys.exit(1)


if __name__=='__main__':
    try: main()
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError, np.linalg.LinAlgError) as e:   # unreadable file, malformed argument: exit 2, never the "objects moved" code 1
        print(f'cannot use the inputs ({type(e).__name__}): {e}',file=sys.stderr); sys.exit(2)
