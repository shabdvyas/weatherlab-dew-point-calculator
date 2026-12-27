"""Dew point calculator using Magnus-Tetens approximation."""
import math

def dew_point_c(temp_c, rh_percent):
    if not 0 < rh_percent <= 100: raise ValueError("RH must be 0-100")
    a,b=17.27,237.7
    alpha=(a*temp_c/(b+temp_c))+math.log(rh_percent/100.0)
    return b*alpha/(a-alpha)

def frost_point_c(temp_c, rh_percent):
    dp=dew_point_c(temp_c,rh_percent)
    if dp>=0: return dp
    # Magnus over ice coefficients
    a,b=21.875,265.5
    alpha=(a*temp_c/(b+temp_c))+math.log(rh_percent/100.0)
    return b*alpha/(a-alpha)

def comfort(dp):
    if dp<10: return "Dry / comfortable"
    if dp<16: return "Comfortable"
    if dp<18: return "Slightly humid"
    if dp<21: return "Humid"
    if dp<24: return "Very humid / muggy"
    return "Oppressive"

def rh_from_dew_point(temp_c, dp_c):
    a,b=17.27,237.7
    return 100*math.exp(a*dp_c/(b+dp_c)-a*temp_c/(b+temp_c))

if __name__=="__main__":
    for t,rh in [(30,70),(25,50),(35,40),(10,90),(-5,80)]:
        dp=dew_point_c(t,rh)
        print(f"T={t}C RH={rh}% -> Dew point {dp:.1f}C, Frost point {frost_point_c(t,rh):.1f}C, {comfort(dp)}")
    print(f"Check inverse: T=30C DP=20C -> RH {rh_from_dew_point(30,20):.1f}%")
