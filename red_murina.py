from brian2 import *
import matplotlib.pyplot as plt

prefs.codegen.target = 'numpy' # Mantenemos numpy para pruebas rápidas

# 1. Parámetros de la simulación y del fármaco
N = 100000            # Total de neuronas
N_exc = int(N*0.8)  # 800 Excitatorias (Glutamato)
N_inh = int(N*0.2)  # 200 Inhibitorias (GABA)
tau = 20*ms

# === TU VARIABLE FARMACOLÓGICA ===
# Aumenta este valor para simular Diazepam (potencia GABA)
# Disminúyelo para simular excitación / convulsiones
peso_inhibitorio = -2.0  
peso_excitatorio = 0.5   

# 2. Ecuaciones (Leaky Integrate-and-Fire con ruido de fondo)
# Añadimos 'sigma' para darle ruido estocástico biológico a la entrada
eqs = '''
dv/dt = (0 - v)/tau + sigma*xi*tau**-0.5 : 1
sigma : 1
'''

# 3. Crear la población murina y definir el "disparo" (threshold)
# Si v supera 1, la neurona dispara y se reinicia a 0
G = NeuronGroup(N, eqs, threshold='v>1', reset='v=0', method='euler')
G.sigma = 0.5  # Nivel de ruido basal

# Dividir en subgrupos
G_exc = G[:N_exc]
G_inh = G[N_exc:]

# 4. Crear las Sinapsis (Conexiones físicas)
# Las neuronas excitatorias suman voltaje al objetivo
S_exc = Synapses(G_exc, G, on_pre=f'v += {peso_excitatorio}')
S_exc.connect(p=0.1) # Se conectan con un 10% de probabilidad

# Las neuronas inhibitorias restan voltaje (Hiperpolarizan)
S_inh = Synapses(G_inh, G, on_pre=f'v += {peso_inhibitorio}')
S_inh.connect(p=0.1)

# 5. Monitorear los disparos (Spike Monitor para crear el Raster Plot)
spike_monitor = SpikeMonitor(G)

# 6. Ejecutar simulación por 1 segundo (1000 ms)
print("Simulando red murina...")
run(1000*ms)

# Imprimirá un estimado de tiempo cada 10 segundos en la terminal
run(1000*ms, report='text', report_period=10*second)

# 7. Graficar el Raster Plot (Cuándo disparó cada neurona)
plt.plot(spike_monitor.t/ms, spike_monitor.i, ',k')
plt.xlabel('Tiempo (ms)')
plt.ylabel('Índice de Neurona')
plt.title(f'Raster Plot - Peso GABA: {peso_inhibitorio}')
plt.show()