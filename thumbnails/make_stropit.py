"""„M-A STROPIT!” (cerut de proprietar, 1 ian 2027, 19:56): același fermier cu mâna spre avion, avionul în zbor îl stropește."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
B=lambda s:low(base(s,0,0,1,.74,1.18),430,.5)
go("ep005_11_m_a_stropit.jpg",B("src/stropit1.jpg"),[("M-A STROPIT!",1262,650,182,RD,"r")])
