#!/usr/bin/env python3
"""Widen the part of a flattened photo that sits nearer the camera than the reference plane
(a truck cab, a protruding handle) and so came out too narrow.

Usage: python3 stretch_region.py input.png output.png --keep-from 645 --blend 85 --factor 1.14 [--side left]
  --keep-from  with --side left, everything from this x to the right stays untouched
               (usually where the flattened plane begins)
  --blend      width in pixels over which the stretch eases from 1 to the factor, so no seam shows
  --factor     stretch ratio. Measure something that must be round (a wheel): factor = its height / its width
  --side       left stretches the area left of keep-from, right stretches the area to its right

The canvas grows by the stretched amount; the script prints how far pixels moved.
A .jpg output is written without transparency; use .png to keep it. Run the object's mask through
the same command so it still fits.
"""
import argparse, sys, numpy as np
from PIL import Image


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--keep-from',type=float,required=True); ap.add_argument('--blend',type=float,default=80)
    ap.add_argument('--factor',type=float,required=True); ap.add_argument('--side',default='left',choices=['left','right'])
    a=ap.parse_args()
    if a.factor<=0 or a.blend<0: raise ValueError('--factor must be greater than 0 and --blend 0 or more')
    im=np.array(Image.open(a.src).convert('RGBA')).astype(float)
    if a.side=='right': im=im[:,::-1]; 
    H,W,_=im.shape
    xb=(W-a.keep_from) if a.side=='right' else a.keep_from; xa=xb-a.blend
    xs=np.arange(W)+0.5
    s=np.where(xs>=xb,1.0,np.where(xs<=xa,a.factor,a.factor+(1-a.factor)*(xs-xa)/max(a.blend,1e-6)))
    # input column x -> output column position (columns right of the reference x stay put)
    cum=np.concatenate([[0],np.cumsum(s)]); base=np.interp(xb,np.arange(W+1),cum)
    outpos=cum-base+xb
    shift=int(np.ceil(-outpos[0])); outpos+=shift; NW=int(np.ceil(outpos[-1]))
    inv=np.interp(np.arange(NW)+0.5,outpos,np.arange(W+1))-0.5
    i0=np.clip(np.floor(inv).astype(int),0,W-1); i1=np.clip(i0+1,0,W-1); f=(inv-np.floor(inv))[None,:,None]
    res=im[:,i0]*(1-f)+im[:,i1]*f
    if a.side=='right': res=res[:,::-1]
    res=Image.fromarray(res.clip(0,255).astype(np.uint8))
    if a.out.lower().endswith(('.jpg','.jpeg')): res=res.convert('RGB')
    res.save(a.out)
    print(f'new width {NW}, shifted {shift}px toward the stretched side')


if __name__=='__main__':
    try: main()
    except (OSError, ValueError, ZeroDivisionError, np.linalg.LinAlgError) as e:   # unreadable file, malformed argument: exit 2, never the "objects moved" code 1
        print(f'cannot use the inputs ({type(e).__name__}): {e}',file=sys.stderr); sys.exit(2)
