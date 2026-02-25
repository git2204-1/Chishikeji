b=[0,0,0,0,0,0,0,0,0,0]
b[1]=[(2,1),(2,2),(2,3),(2,4),(2,5)]
b[2]=[(1,1),(2,1),(3,1),(3,2),(3,3),(2,3),(1,3),(1,4),(1,5),(2,5),(3,5)]
b[3]=[(1,1),(2,1),(3,1),(3,2),(3,3),(2,3),(1,3),(3,4),(1,5),(2,5),(3,5)]
b[4]=[(1,3),(2,3),(3,3),(1,1),(1,2),(3,1),(3,2),(3,4),(3,5)]
b[5]=[(1,1),(2,1),(3,1),(1,2),(3,3),(2,3),(1,3),(3,4),(1,5),(2,5),(3,5)]
b[6]=[(1,1),(2,1),(3,1),(1,2),(3,3),(2,3),(1,3),(3,4),(1,5),(2,5),(3,5),(1,4)]
b[7]=[(1,1),(2,1),(3,1),(3,2),(3,3),(3,4),(3,5)]
b[8]=[(1,1),(2,1),(3,1),(1,2),(3,3),(2,3),(1,3),(3,4),(1,5),(2,5),(3,5),(1,4),(3,2)]
b[9]=[(1,1),(2,1),(3,1),(1,2),(3,3),(2,3),(1,3),(3,4),(1,5),(2,5),(3,5),(3,2)]
b[0]=[(1,1),(2,1),(3,1),(1,2),(3,3),(1,3),(3,4),(1,5),(2,5),(3,5),(1,4),(3,2)]
spec=['zombie','warden']
c=spec[0]
d=spec[1]

a="""summon """+c+"""
data merge entity @n[type="""+c+"""] {NoAI:1b}
data merge entity @n[type="""+c+"""] {IsBaby:0b}
tp @n[type="""+c+"""]"""

l="""summon """+d+"""
data merge entity @n[type="""+d+"""] {IsBaby:0b}
tp @n[type="""+d+"""]"""
tl=[-1.0, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]


def draw(n):
    t=""
    for x in range(1,4):
        for y in range(1,6):
            if ((x,y) in b[n])==0:
                pass
            else:
                t+=(a+" ~"+str(x+50)+" -62 ~"+str(y+50))
                t+="\n"
    return t

def lezi():
    t=""
    for x in tl:
        for y in tl:
            t+=(l+" ~-"+str(x+50)+" -62 ~-"+str(y+50))
            t+="\n"
    st="F:/Minecraft(Onlyforschool)/.minecraft/versions/1.21.1-Fabric 0.16.14/saves/Chishikeji/datapacks/Chishidatas/data/first/function"+"/"+"shit"+".mcfunction"
    with open(st, "w") as file:
        file.write(t)
    
    
lezi()
for i in [0,1,2,3,4,5,6,7,8,9]:
    st="F:/Minecraft(Onlyforschool)/.minecraft/versions/1.21.1-Fabric 0.16.14/saves/Chishikeji/datapacks/Chishidatas/data/first/function"+"/"+str(i)+".mcfunction"
    with open(st, "w") as file:
        file.write(draw(i))
