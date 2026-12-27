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
# 同一规则复核两个跨年窗口。单位为千新台币。
# 依次为半年、九月、全年累计购建及次年Q1购建，九月、全年及次年Q1新增，
# 九月、全年及次年Q1承包商和设备商应付调整，九月及年末合同负债、
# 次年Q1从年初余额确认的收入，九月、全年及次年Q1营收。
def winter(year, paid, added, supplier, deferred, revenue):
    half, nine, full, q1 = paid
    q3, q4 = nine-half, full-nine
    def quarter_change(row):
        return row[2] - (row[1]-row[0])
    out = (q4-q3, quarter_change(added), q1-q4, quarter_change(supplier),
           deferred[1]-deferred[0], quarter_change(revenue))
    print(year, 'paid Q4-Q3, additions Q1-Q4, paid Q1-Q4, payable adj change, CL change, sales Q1-Q4', out)
    print('Q1 opening balance conversion %, share of sales %',
          round(100*deferred[2]/deferred[1], 3), round(100*deferred[2]/revenue[2], 3))
    return out

w25 = winter(2025, (386979486,594058374,956006536,330826730),
             (475365683,798507337,323484279), (49519008,-17988093,-2415721),
             (86939340,89435361,43655565), (2025846521,2894307699,839253664))
w26 = winter(2026, (628052531,915504525,1272410529,350762799),
             (824745750,1160977750,414530014), (11357968,12550400,-65169539),
             (45916467,49954384,11706743), (2762963851,3809054272,1134103440))
for row in (w25, w26):
    assert row[0] > 0 and row[1] > 0 and row[2] < 0 and row[4] > 0
assert w25[5] < 0 < w26[5]
assert w25[3] > 0 > w26[3] and w26[2]-w26[3] == 60218766
print('paid change excluding payable adjustment change', w25[2]-w25[3], w26[2]-w26[3])
print('price input, cash award liability change', 1820-1510, 151339-330836)

# SEC net revenue tables, NT$ thousand. Columns: consolidated, wafer, N3, N5, N7, HPC, smartphone.
q3=[989918318,860962390,198608328,323170791,117257604,558592346,296745654]
nine=[2762963851,2370425365,546040622,867248267,334505513,1612970845,780316588]
fy=[3809054272,3272553470,794341375,1179907181,459258062,2192931014,1110816364]
q1=[1134103440,968112334,245950127,351196799,128849905,694743789,294121844]

q4=diff(fy,nine)
def full(q):
 t,w,a,b,c,h,p=q
 return q+[t-w,w-a-b-c,t-h-p]
for q,n in zip([q3,q4,q1],[4085,3961,4174]):
 print('level',full(q),'NTD per 12in equiv',round(q[1]/n,2),'N3+5+7 share',round(sum(q[2:5])/q[1]*100,3))
for a,b,na,nb in [(q3,q4,4085,3961),(q4,q1,3961,4174)]:
 t,w,x,y,z,h,p,o,r,k=diff(full(b),full(a))
 assert t==h+p+k==w+o==x+y+z+r+o
 volume=a[1]*(nb-na)/na
 print('change',t,w,x,y,z,h,p,o,r,k,'wafer volume at prior average, residual',round(volume),round(w-volume),'HPC minus wafer change',h-w)
 print('HPC x N3 feasible bounds',max(0,b[5]+b[2]-b[0]),min(b[5],b[2]))
assert q4[2]>q1[2] and q1[3]>q4[3] and q1[5]>q4[5] and q1[6]<q4[6]
assert q4[1]>q3[1] and q4[3]<q3[3]


from datetime import date

def subsidy(net):
    return min(.15*net,500) if 0 < net <= 6000 else 0
assert [subsidy(n) for n in [5999,6000,6001,8999]]==[500,500,0,0]
assert 8999-6000==2999
print('conditional at list, threshold control',[(n,subsidy(n)) for n in [5999,6000,6001,8999]])
print('days from announcement of assurance to fiscal close',(date(2025,7,27)-date(2025,7,14)).days)
assert 41.1 > 39.1
print('DC sequential % from rounded values',100*(41.1/39.1-1))
assert 1054378499+558592346==1612970845
print('HPC Q3 relative to Q2, NT$ thousand, %',558592346-561155353,100*(558592346/561155353-1))
assert -0.5<100*(558592346/561155353-1)<0
print('A conditional OI threshold FX at 33 and 47.5%',463.42/33/.475)
print('A managerial high corner GM 57.5 to 58.6 FX only threshold',29*(1+110/40/100))
print('ex post Q3 guide FX deviation bp sensitivity',40*100*(29.91/29-1))
assert 33*29*.475<463.42<33*29.91*.475
assert 40*100*(29.91/29-1)<200

assert (q4[2]-q1[2],q1[3]-q4[3],q1[5]-q4[5])==(2350626,38537885,114783620)
assert q1[0]-q4[0]==88013019 and q4[0]-q3[0]==56172103
assert q4[5]+q4[2]<q4[0] and q1[5]+q1[2]<q1[0]
print("PASS")
