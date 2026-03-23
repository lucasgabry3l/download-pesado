import time
import matplotlib.pyplot as plt
from pysnmp.hlapi import *

# CONFIGURAÇÃO
ip = '127.0.0.1'
community = 'public'
oid = '1.3.6.1.2.1.2.2.1.10.2'

tempo = []
velocidade = []

# FUNÇÃO SNMP
def get_snmp():
    g = getCmd(
        SnmpEngine(),
        CommunityData(community),
        UdpTransportTarget((ip, 161)),
        ContextData(),
        ObjectType(ObjectIdentity(oid))
    )

    errorIndication, errorStatus, errorIndex, varBinds = next(g)

    if errorIndication or errorStatus:
        return None
    else:
        for varBind in varBinds:
            return int(varBind[1])

# VISUAL MODERNO
plt.style.use('dark_background')

fig, ax = plt.subplots()
fig.canvas.manager.set_window_title("Dashboard Profissional de Rede")

inicio = time.time()
ultimo = None

while True:
    valor = get_snmp()

    if valor is not None:
        t = time.time() - inicio

        if ultimo is not None:
            delta = valor - ultimo
            mbps = (delta * 8) / (1024 * 1024)
        else:
            mbps = 0

        ultimo = valor

        tempo.append(t)
        velocidade.append(mbps)

        ax.clear()

        # --- GRÁFICO VELOCIDADE ---
        ax.plot(tempo, velocidade)
        ax.set_title("Velocidade de Download (Mbps)", fontsize=16)
        ax.set_xlabel("Tempo (s)")
        ax.set_ylabel("Mbps")
        ax.grid(alpha=0.3)

        # número grande (estilo dashboard)
        ax.text(0.02, 0.90, f"{mbps:.2f}",
                transform=ax.transAxes,
                fontsize=20)

        plt.pause(1)

    time.sleep(1)