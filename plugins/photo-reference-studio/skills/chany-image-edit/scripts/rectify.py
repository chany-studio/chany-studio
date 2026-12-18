#!/usr/bin/env python3
"""Flatten one plane in a photo (a truck side, a box front, a sign) so it faces the camera squarely.

Usage:
  python3 rectify.py input.jpg output.png --corners "645,300 1765,458 1765,710 645,702" --ratio 9.6:2.6
  --corners  four corners of the plane to flatten, in order: top-left top-right bottom-right bottom-left
  --ratio    the plane's real width:height in any shared unit (metres, box counts). The left edge sets the height.
  --size     instead of a ratio, the output rectangle as WIDTHxHEIGHT pixels (for example 1530x402)
  --mask     the object's cut-out mask (white = object); it is moved by the same transform and
             written as output_mask.png, so the mask still fits the flattened photo

Output: the whole photo moved by the same transform (outside is magenta 255,0,255) and
output_valid.png (white = where real photo pixels exist). Transparency in the input is dropped:
pass the cut-out as --mask instead. Exit code 2 means the arguments could not be used.

Only the chosen plane becomes correct. Anything in front of or behind that plane keeps a wrong
proportion: fix the nearer part with stretch_region.py and redraw the background instead of bending it.
"""
import argparse, sys, numpy as np
from PIL import Image


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--corners',required=True); ap.add_argument('--ratio'); ap.add_argument('--size'); ap.add_argument('--mask')
    a=ap.parse_args()
    try: src=[tuple(map(float,p.split(','))) for p in a.corners.split()]
    except ValueError: print('--corners needs four "x,y" pairs separated by spaces',file=sys.stderr); sys.exit(2)
    if len(src)!=4 or any(len(p)!=2 for p in src): print('--corners needs exactly four "x,y" pairs: top-left top-right bottom-right bottom-left',file=sys.stderr); sys.exit(2)
    x0,y0=src[0]
    H=float(np.hypot(src[3][0]-src[0][0],src[3][1]-src[0][1]))
    if a.size: L,H=map(float,a.size.lower().split('x'))
    elif a.ratio: rw,rh=map(float,a.ratio.split(':')); L=H*rw/rh
    else: L=float(np.hypot(src[1][0]-src[0][0],src[1][1]-src[0][1]))
    dst=[(x0,y0),(x0+L,y0),(x0+L,y0+H),(x0,y0+H)]
    def homog(frm,to):
        A=[];B=[]
        for (x,y),(u,v) in zip(frm,to):
            A+= [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
        return np.append(np.linalg.solve(np.array(A),np.array(B)),1).reshape(3,3)
    im=Image.open(a.src).convert('RGB'); w,h=im.size
    F=homog(src,dst)   # input -> output
    pts=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]]).T; q=F@pts; q=q[:2]/q[2]
    ox,oy=min(0,q[0].min()),min(0,q[1].min()); W=int(np.ceil(max(q[0].max(),w)-ox)); Ht=int(np.ceil(max(q[1].max(),h)-oy))
    dst2=[(x-ox,y-oy) for x,y in dst]
    c=homog(dst2,src).flatten()[:8]   # output -> input
    out=im.transform((W,Ht),Image.PERSPECTIVE,tuple(c),Image.BICUBIC,fillcolor=(255,0,255))
    val=Image.new('L',im.size,255).transform((W,Ht),Image.PERSPECTIVE,tuple(c),Image.NEAREST,fillcolor=0)
    out.save(a.out); val.save(a.out.rsplit('.',1)[0]+'_valid.png')
    if a.mask:
        mk=Image.open(a.mask).convert('L').resize(im.size).transform((W,Ht),Image.PERSPECTIVE,tuple(c),Image.BILINEAR,fillcolor=0)
        mk.save(a.out.rsplit('.',1)[0]+'_mask.png')
    print(f'size {W}x{Ht}, flattened plane at x={dst2[0][0]:.0f} y={dst2[0][1]:.0f} width {L:.0f} height {H:.0f}, origin shift ({-ox:.0f},{-oy:.0f})')


if __name__=='__main__':
    try: main()
    except (OSError, ValueError, ZeroDivisionError, np.linalg.LinAlgError) as e:   # unreadable file, malformed argument: exit 2, never the "objects moved" code 1
        print(f'cannot use the inputs ({type(e).__name__}): {e}',file=sys.stderr); sys.exit(2)
