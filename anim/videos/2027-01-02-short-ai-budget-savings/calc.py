b={'delivery':3200,'groceries':1800,'ott':1150,'cabs':1600,'mobile':350,'gym':1200,'eating_out':700}
r={'delivery':1200,'groceries':2000,'ott':400,'cabs':1000,'mobile':350,'gym':1000,'eating_out':700}
T=sum(b.values()); R=sum(r.values()); freed=T-R
print('budget total',T,'revised',R,'freed',freed, f'{freed/T:.1%} of budget')
d=b['delivery']-r['delivery']; g=r['groceries']-b['groceries']
print('delivery cut',d,'grocery rise',g,'net food',d-g)
print('delivery share of freed (gross)',f'{d/freed:.1%}','(net of grocery rise)',f'{(d-g)/freed:.1%}','claimed: about two-thirds = 66.7%')
print('delivery share of budget',f'{b["delivery"]/T:.0%}')
print('yearly freed',freed*12)
