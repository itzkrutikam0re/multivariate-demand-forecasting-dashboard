# Reproducible simulated data generator (requires Python 3)
import random, math, csv
from datetime import date, timedelta
random.seed(17)
with open("simulated_weekly_retail_data.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["Week Start","Week No","Price Index","Promotion","Marketing Spend Index","Footfall","Demand Units"])
    for i in range(104):
        d=date(2024,1,1)+timedelta(weeks=i); week=i%52+1
        price=100+4*math.sin(i/13)+random.uniform(-2,2)
        promo=int(week in [5,6,18,19,30,31,45,46] or random.random()<0.12)
        marketing=8+2*math.sin(i/9)+random.uniform(-1.5,1.5)
        footfall=1200+160*math.sin(2*math.pi*week/52)+i*1.8+random.gauss(0,65)
        demand=520-2.8*price+115*promo+14*marketing+0.22*footfall+180*math.sin(2*math.pi*week/52)+random.gauss(0,35)
        w.writerow([d.isoformat(),week,round(price,3),promo,round(marketing,3),round(footfall,1),round(demand,1)])
