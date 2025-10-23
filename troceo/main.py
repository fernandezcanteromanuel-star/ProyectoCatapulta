from municion import Municion
from catapulta import Catapulta
from estado import Estado

def demo():
    c = Catapulta(peso_kg=1.2, potencia=9.0)
    c.agregar_municion(Municion("pompom_pequeno", 0.005))
    c.agregar_municion(Municion("pompom_grande", 0.02))

    print("Estado inicial:", c.estado)
    print("Inventario:", c.municiones)

    print(c.cargar(0))
    print("Estado tras cargar:", c.estado)
    resultado = c.disparar(angulo_deg=45)
    print("Resultado del disparo:", resultado)

    resultado2 = c.disparar(angulo_deg=45)
    print("Segundo disparo (sin carga):", resultado2)

    print(c.cargar(0))
    est = c.estimar_alcance(30)
    print(f"Estimación de alcance a 30°: {est:.3f} m")

if __name__ == '__main__':
    demo()
