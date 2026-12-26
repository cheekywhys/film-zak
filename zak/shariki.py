"""shariki.py — УТВЕРЖДЁННЫЕ шарики Cheeky Whys (26.12.2026). Единственный вход: from shariki import *
bg — кадр RGB uint8. size(1080,1920) — размер кадра. sharik(bg,'us',CALM,fr,x,y,r,...) рисует готовый шар в одежде.
x,y — точка на полу (низ шара), r — радиус в точках, h — высота прыжка в точках, sq — сплющивание 0…0.4, rot — наклон,
лицо — словарь (CALM, GRIN, WORRY, SCARE, WIDE, ARC, DIZZY, SMIRK, LAUGH; dict(CALM,yaw=.5,px=.6) — поворот головы и взгляд),
S — состояние одежды: S=sim(pos,'us',сек); S(t), где pos(t)=(x/r, h/r, наклон, yaw). hand=0…1 — ладошка держит шляпу. fr — кадр при 30 к/с."""
from smes import *
import film as _F
SMIRK=SM
def size(w,h): _F.W,_F.H=w,h
def sharik(bg,n,g,fr,x,y,r,h=0,sq=0.,rot=0.,S=None,hand=0.,dark=0.): return odet(bg,n,g,int(fr),x,y,r,h,sq,rot,S,dark=dark,hand=hand)
STRANY=('us','br','jp','de','it','ru','gb','eg','in','au','nz','fr','ca')
