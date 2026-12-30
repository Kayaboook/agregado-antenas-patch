import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
df=pd.read_csv('DR6.csv', sep=";")
theta=df.loc[:,'theta']
theta=np.radians(theta)
FE_DB=df.iloc[:,1]
plt.polar((theta), FE_DB)
plt.title('Diagrama de radiação do fator de elemento')
plt.xlabel('theta (rad)/(grau)')
plt.ylabel('Ganho (dB)')  
plt.show()