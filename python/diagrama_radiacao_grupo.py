import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
df=pd.read_csv('DR6.csv', sep=";")
theta1=df.loc[:,'theta']
theta1=np.radians(theta1)
FE_DB=df.iloc[:,1]
N=16
n=1
c=3e8  
f=1.9e9
lambda_=c/f
d=0.6*lambda_
theta_deg = np.linspace(0,360,10000)
#interpolar o fator do elemento
FE_DB = np.interp(theta_deg, np.degrees(theta1), FE_DB)
beta=np.radians(-30) # em radianos
print(np.degrees(beta))
cos_gama=np.cos(np.radians(theta_deg)) # em radianos
def fator_agregado_lienar(d,lambda_,N,cos_gama,beta):
    psi=((2*np.pi*d*cos_gama)/lambda_) +beta
    f_a=np.sin(N*psi/2)/np.sin(psi/2)   
    return abs(f_a)
fa=fator_agregado_lienar(d,lambda_,N,cos_gama,beta)
fa_norm=fa/np.max(fa)
diagrama = fa*10**(FE_DB/10)
dia_norm = diagrama / np.max(diagrama)
fig, ax = plt.subplots(1, 3, figsize=(15, 6), subplot_kw={'projection': 'polar'})

# Elemento isolado
ax[0].plot(np.radians(theta_deg), FE_DB)
ax[0].set_title("fator do elemento (dB)")
ax[0].grid(True)

# Fator de agregado
ax[1].plot(np.radians(theta_deg), 10 * np.log10(fa_norm))
ax[1].set_title("Fator de Agregado (dB)")
ax[1].grid(True)

# Diagrama total
ax[2].plot(np.radians(theta_deg), 10 * np.log10(dia_norm))
ax[2].set_title("Diagrama Total (dB)")
ax[2].grid(True)

plt.tight_layout()
plt.show()
#_____________________calculo do maximo e nulus do diagrama de radiação
theta_max = np.arccos(-beta*lambda_/(2 * np.pi * d))
print("O ângulo do máximo do diagrama de radiação é: ", np.degrees(theta_max))
for n in range(1, N):
    theta_null = np.arccos(((-2*np.pi*n/N) - beta)/(2 * np.pi * d/lambda_))
    print(f"O ângulo do nulo {n} do diagrama de radiação é: ", np.degrees(theta_null))
theta_null = np.arccos(((-2*np.pi*n/N) - beta)/(2 * np.pi * 0.6))
print("O ângulo do nulo do diagrama de radiação é: ", np.degrees(theta_null))
beta=-2*np.pi*d*np.cos(np.radians(75))/lambda_
print("A diferença de fase entre os elementos é: ", np.degrees(beta))