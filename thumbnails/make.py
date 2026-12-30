import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]; O="thumbnails/ep005_"
go(O+"1_20.jpg",low(base(f"{R}/img/a02_urca.jpg",.5,.35,.98,.60,1.3),330,.6),[("20 ÎNTR-UN",36,470,190,I,"l"),("AVION",36,695,235,RD,"l")])
go(O+"2_sub_radar.jpg",low(base(f"{R}/img/f05_binoclu.jpg",.5,.2,.98,.58,1.3),330,.6),[("SUB",36,440,240,I,"l"),("RADAR",36,695,265,RD,"l")])
go(O+"3_evadare.jpg",low(base(f"{R}/img/h11_fermier.jpg",.4,.2,.95,.60,1.3),330,.6),[("AU SCĂPAT",36,690,255,RD,"l")])
go(O+"4_mana.jpg",low(base(f"{R}/img/a03_mana.jpg",.5,.3,.98,.60,1.3),330,.6),[("URCĂ!",36,690,290,RD,"l")])
