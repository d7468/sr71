import matplotlib.pyplot as plt
gamma = 1.4
T = 216.65

mach = [0,0.5,1,1.5,2,2.5,3,3.2]

temp = []
for m in mach:
    T_m = T * (1 + ((gamma - 1) / 2) * m**2)
    temp.append(T_m)

plt.plot(mach, temp, marker='*', linestyle='-', color='red')
plt.xlabel('Mach Number')
plt.ylabel('Temperature')
plt.title('Temperature vs Mach Number')
plt.grid(True)
plt.show()
