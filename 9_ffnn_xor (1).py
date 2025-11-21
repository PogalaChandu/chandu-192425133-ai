# Simple 2-2-1 network for XOR with sigmoid activations using known good weights.
import math
def sigmoid(x): return 1/(1+math.exp(-x))

# Pretrained tiny network
W1 = [[10, -10],
      [10, -10]]
b1 = [-5, 15]
W2 = [10, 10]
b2 = -15

def forward(x):
    # x: [x1,x2]
    h = [sigmoid(W1[0][0]*x[0] + W1[1][0]*x[1] + b1[0]),
         sigmoid(W1[0][1]*x[0] + W1[1][1]*x[1] + b1[1])]
    y = sigmoid(W2[0]*h[0] + W2[1]*h[1] + b2)
    return y

if __name__=="__main__":
    data=[([0,0],0),([0,1],1),([1,0],1),([1,1],0)]
    for x,t in data:
        y=forward(x)
        print(x, "->", round(y,3), "(target", t,")")
