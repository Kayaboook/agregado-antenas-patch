import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


N=16
c=3e8  
f=1.9e9
lambda_=c/f
d=0.6*lambda_
beta=np.radians(-30) # em radianos
print(np.degrees(beta))
theta=np.radians(np.linspace(0,360,3600))
cos_gama=np.cos(theta) # em radianos
def fator_agregado_lienar(d,lambda_,N,cos_gama,beta):
    psi=((2*np.pi*d*cos_gama)/lambda_) +beta
    f_a=np.sin(N*psi/2)/np.sin(psi/2)   
    return abs(f_a)
fa=fator_agregado_lienar(d,lambda_,N,cos_gama,beta)
fa_norm=fa/np.max(fa)
plt.polar((theta), 10*np.log10(fa_norm))
plt.title('Diagrama de radiação do fator de agregado')
plt.xlabel('theta (rad)/(grau)')
plt.ylabel('Ganho (dB)')
plt.show()