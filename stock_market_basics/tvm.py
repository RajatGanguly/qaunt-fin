from math import exp

def future_discrete_value(x, r, n):
    return x*(1+r)**n

def present_discrete_value(x, r, n):
    return x/(1+r)**n

def future_continuous_value(x, r, t):
    return x*exp(r*t)

def present_continuous_value(x, r, t):
    return x/exp(r*t)

if __name__ == "__main__":
    x = 100 # value of investment
    r = 0.05 # interest
    n = 5 #time - years

    print("Future value of discrete x: ", future_discrete_value(x, r, n))
    print("Present value of discrete x: ", present_discrete_value(x, r, n))
    print("Future value of continuous x: ", future_continuous_value(x, r, n))
    print("Present value of continuous x: ", present_continuous_value(x, r, n))