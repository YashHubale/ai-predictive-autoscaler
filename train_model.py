from sklearn.linear_model import LinearRegression
import math

def traffic(t):
    return round(100 + 65 * math.sin(t / 12))

def train():
    x = [[traffic(t-2), traffic(t-1), traffic(t)] for t in range(2, 240)]
    y = [traffic(t+3) for t in range(2, 240)]
    return LinearRegression().fit(x,y)

if __name__ == '__main__':
    model = train()
    print('Sample prediction:', model.predict([[100,105,110]])[0])
