"""Bounded numeric primitives adapted from local editorial motion."""
import math

def _number(x):
    if type(x) not in (int,float) or not -1e12 <= x <= 1e12 or not math.isfinite(x):
        raise ValueError("expected finite number in supported range")
    return float(x)

def clamp(x):return max(0.,min(1.,_number(x)))

def ease(x,mode="smooth"):
    t=clamp(x)
    if mode=="smooth":return t*t*(3-2*t)
    if mode=="cinematic":return t*t*t*(t*(t*6-15)+10)
    if mode=="out":return 1-(1-t)**3
    if mode=="in":return t**3
    raise ValueError("unknown easing")

def progress(t,start,end,mode="cinematic"):
    t,start,end=map(_number,(t,start,end))
    if not end>start:raise ValueError("invalid timing")
    if t<=start:return ease(0,mode)
    if t>=end:return ease(1,mode)
    return ease((t-start)/(end-start),mode)

def project(x,y,z,focus=1000,camera=(0,0)):
    if not isinstance(camera,(tuple,list)) or len(camera)!=2:raise ValueError("two camera coordinates required")
    x,y,z,focus=map(_number,(x,y,z,focus))
    camera=tuple(map(_number,camera))
    if focus<=0 or z<=-focus*.8:raise ValueError("invalid depth")
    s=focus/(focus+z)
    return (540+(x-540-camera[0])*s,960+(y-960-camera[1])*s,s)

def bezier(points,t):
    if not isinstance(points,(tuple,list)) or len(points)!=4 or any(not isinstance(p,(tuple,list)) or len(p)!=2 for p in points):raise ValueError("four 2D points required")
    points=tuple(tuple(map(_number,p)) for p in points)
    t=clamp(t);u=1-t
    return tuple(u**3*points[0][i]+3*u*u*t*points[1][i]+3*u*t*t*points[2][i]+t**3*points[3][i] for i in range(2))

def caption_lines(text,max_chars=26,max_lines=2):
    if not isinstance(text,str) or len(text)>50000:raise ValueError("expected bounded text")
    if type(max_chars) is not int or type(max_lines) is not int or not 1<=max_chars<=1000 or not 1<=max_lines<=1000:raise ValueError("invalid caption limits")
    words=text.split();lines=[];line=""
    for word in words:
        if len(word)>max_chars:raise ValueError("caption word too long")
        candidate=(line+" "+word).strip()
        if len(candidate)>max_chars:lines.append(line);line=word
        else:line=candidate
    if line:lines.append(line)
    if not lines or len(lines)>max_lines:raise ValueError("caption requires another timed segment")
    return lines


def sample_keyframes(frames,t,mode="cinematic"):
    """Interpolate bounded scalar keyframes, clamping outside their range."""
    if not isinstance(frames,(list,tuple)) or not 2<=len(frames)<=1000:raise ValueError("invalid keyframes")
    t=_number(t);ease(0,mode)
    points=[]
    for p in frames:
        if not isinstance(p,(list,tuple)) or len(p)!=2:raise ValueError("time and value required")
        x,y=map(_number,p)
        if points and x<=points[-1][0]:raise ValueError("strictly increasing times required")
        points.append((x,y))
    if t<=points[0][0]:return points[0][1]
    for (a,x),(b,y) in zip(points,points[1:]):
        if t<=b:return x+(y-x)*progress(t,a,b,mode)
    return points[-1][1]
