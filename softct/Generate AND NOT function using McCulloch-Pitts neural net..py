
# AND / NOT Function using McCulloch-Pitts Network

x1 = [1, 1, 0, 0]
x2 = [1, 0, 1, 0]

w1 = 1
w2 = 1

yin1 = [x1[i]*w1 + x2[i]*w2 for i in range(4)]
yin2 = [x1[i]*w1 - x2[i]*w2 for i in range(4)]

y1 = [1 if v >= 2 else 0 for v in yin1]  # AND
y2 = [1 if v >= 1 else 0 for v in yin2]  # NOT-like

print("X1:", x1)
print("X2:", x2)
print("yin1:", yin1)
print("yin2:", yin2)
print("AND Output:", y1)
print("NOT Output:", y2)

