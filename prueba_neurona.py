from brian2 import *
import matplotlib.pyplot as plt

# Usamos numpy por ahora para evitar tiempos de compilación largos en la prueba
prefs.codegen.target = 'numpy' 

# Constante de tiempo de la membrana

tau = 10*ms

# Ecuación diferencial del voltaje
eqs = '''
dv/dt = (1-v)/tau : 1
'''

# Instanciar el grupo neuronal
G = NeuronGroup(1, eqs, method='exact')
G.v = 0 

# Monitor de estado para registrar la salida
M = StateMonitor(G, 'v', record=0)

# Ejecutar por 50 milisegundos
run(500*ms)

# Visualizar la respuesta del sistema
plt.plot(M.t/ms, M.v[0])
plt.xlabel('Tiempo (ms)')
plt.ylabel('Voltaje (adimensional)')
plt.title('Prueba de Entorno - Respuesta Neuronal')
plt.grid(True)
plt.show()