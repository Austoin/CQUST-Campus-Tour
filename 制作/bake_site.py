"""Bake contact shade and long-range canopy projections from the actual 3D transforms.
The game samples these masks on the ground to complement its four local shadow cascades.
"""
from pathlib import Path
import cv2
import math
import numpy as np
def bake(data,root):
    # 3 px per metre, the origin and coverage match the grounds shader.
    shape=(2520,3990)
    buildings=np.zeros(shape,np.uint8)
    shadow=np.zeros_like(buildings)
    crown=np.zeros_like(buildings)
    def pt(x,z):return (round(3*(x+525.)),round(3*(z+464.)))
    for site,(contour,kind) in zip(data['sites'],data['blocks']):
        h=site[6]
        ground=np.array([pt(x,z) for x,z in contour],np.int32)
        top=np.array([pt(x+.71*h,z-.65*h) for x,z in contour],np.int32)
        cv2.fillPoly(buildings,[ground],255)
        cv2.fillConvexPoly(shadow,cv2.convexHull(np.vstack([ground,top])),255)
    for x,z,k,s,a in data['trees']:
        h=(4.78 if k!=7 else 3.96)*s
        q=pt(x+.71*h,z-.65*h)
        cv2.ellipse(crown,q,(round(9*s),round(7.2*s)),-41.,0.,360.,221,-1)
        cv2.circle(crown,pt(x,z),round(5.3*s),176,-1)
        for i in range(5):
            a+=2.41
            cv2.circle(crown,(int(q[0]+7*math.sin(a)*s),int(q[1]+6*math.cos(a)*s)),round(3.5*s),255,-1)
    def blur(arr,r):return cv2.GaussianBlur(arr,(0,0),r)
    footprint=blur(buildings,6)
    soft=cv2.addWeighted(blur(shadow,1.92),.69,blur(shadow,11.),.31,0)
    foliage=cv2.addWeighted(blur(crown,1.),.48,blur(crown,4.),.52,0)
    tex=cv2.merge((foliage,soft,footprint))
    (Path(root)/'游戏'/'SiteAO.png').write_bytes(cv2.imencode('.png',tex)[1].tobytes())
