# Python 3, standard library. Cash in NT$ thousands. Order: CFO, AR, bonus, inventory, tax.
def diff(x,y):
    return [a-b for a,b in zip(x,y,strict=True)]
def bridge(yr,half,nine,full):
    def total(x):
        return x+[x[0]-sum(x[1:])]
    q3,q4=total(diff(nine,half)),total(diff(full,nine))
    d=diff(q4,q3)
    assert sum(d[1:])==d[0]
    expected = {2024:(228212816,65499569),2025:(298679706,-6490638)}
    assert (d[0],d[0]-d[1]-d[2]-d[4]) == expected[yr]
    if yr == 2025:
        assert d[0]-d[1] == 200183446
    print(yr,'Q3',q3,'Q4',q4,'change',d)
    for ids in [(1,),(2,),(4,),(2,4),(1,2,4)]:
        print('without',ids,d[0]-sum(d[i] for i in ids))
bridge(2024,[813979318,-7806910,28482204,-21493499,-89154446],
       [1205971785,-48256709,-1317621,-41886842,-182449523],
       [1826177068,-69369394,20154206,-36871722,-183640119])
bridge(2025,[1122637757,37276056,45663663,-16324906,-128883523],
       [1549466838,-34794261,3666186,-820253,-266149820],
       [2274975625,-8368318,32484128,-240675,-267557452])
print('Q4 spending, net',1272410529-915504525,725508787-(1272410529-915504525))
def span(r,s,g):
    v=[(r+i*.005)*(s+j*.5)*(g+k*.5)/10000 for i in (-1,1) for j in (-1,1) for k in (-1,1)]
    return round(min(v),5),round(max(v),5)
print('24 HPC, phone',span(759.69,51,19),span(759.69,34,17))
for name,s,g in zip(['HPC','phone','IoT','auto','DCE','other'],[57,30,5,5,1,2],[4,11,3,-1,-22,14]):
    print(name,span(989.92,s,g))
assert span(989.92,30,11)[0]>span(989.92,57,4)[1]
print('USD/wafer proxy change %',100*(33.73/33.10*4085/3961-1))
print('FX bp',[(31.01/29.91-1)*100*k for k in (40,50)])
print('FX maximum half-unit sensitivity bp', (31.015/29.905-1)*5000)
print('arrears %',[100*d/(n+d) for n,d in [(293721132,12279351),(263766991,15763179)]])
print('cash award cost Q4',304140-161333)


print('2025 Q3 HPC, phone',span(933.79,60,0),span(933.79,27,19))
assert span(933.79,27,19)[0] > span(933.79,60,0)[1]
assert span(759.69,51,19)[0] > span(759.69,34,17)[1]
assert (1549466838-1122637757)-(1122637757-625573672)==-70235004
assert 304140-161333==142807
assert (31.015/29.905-1)*5000 < 270
if not __debug__:
    raise RuntimeError("Run without optimization to enable checks")
print("PASS")
