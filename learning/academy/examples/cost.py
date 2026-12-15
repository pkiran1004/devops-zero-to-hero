from decimal import Decimal as D
hours=D(730)
for name,rate in [("baseline",D("0.04")),("candidate",D("0.025"))]:
    total=2*hours*rate+100*D("0.08")+50*D("0.09")
    print(f"{name}: {total:.2f} fictional units/month; {total/2:.2f} per million requests")
