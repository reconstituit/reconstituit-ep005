"""Miniaturi ep. 005 în stilul „E RUPT!” (proprietarul, 31 dec 2026, 00:03): un om strigă. Chipuri inventate."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
import cv2,numpy as np
def elice(f,x0):
    a=cv2.imread(f"src/{f}.jpg"); h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); H,S,V=cv2.split(h); m=(((H<9)|(H>170))&(S>105)&(V>35)).astype(np.uint8); m[:,:int(x0*a.shape[1])]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>2500: k[l==i]=1
    k=cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]*.55*np.array([1.05,1,.97]); cv2.imwrite(f"src/{f}_e.jpg",(a*(1-k)+g*k).clip(0,255).astype(np.uint8),[1,95])
elice("porumb_a" if os.path.exists("src/porumb_a.jpg") else "t5_porumb_a",.42); elice("t5_urcati_b",.6)
from miniatura import *
go("ep005_5_sunt20.jpg",low(base("src/t5_porumb_a_e.jpg",0,0,1,.68,1.2),400,.6),[("SUNT 20!",1250,600,245,RD,"r")])
go("ep005_6_urcati.jpg",low(base("src/t5_urcati_b_e.jpg",0,0,1,.68,1.2),400,.6),[("URCAȚI!",1250,600,245,RD,"r")])
go("ep005_7_jos.jpg",low(base("src/t5_jos_b.jpg",0,0,1,.68,1.2),400,.6),[("ZBOARĂ JOS!",1250,620,200,RD,"r")])
