import asyncio
import json
from AgenteIA.app.agent.agent import run_agent

async def test_agent():
    # Prueba 1: Consulta de avión por ID
    print("Prueba 1: Consulta de avión por ID")
    result = await run_agent("dame el avion con id 1")
    print(json.dumps(result, indent=2))
    
    # Prueba 2: Consulta de todos los aviones
    print("\nPrueba 2: Consulta de todos los aviones")
    result = await run_agent("dame todos los aviones")
    print(json.dumps(result, indent=2))
    
    # Prueba 3: Consulta de pagos
    print("\nPrueba 3: Consulta de pagos")
    result = await run_agent("dame todos los pagos")
    print(json.dumps(result, indent=2))
    
    # Prueba 4: Consulta de reservas
    print("\nPrueba 4: Consulta de reservas")
    result = await run_agent("dame todas las reservas")
    print(json.dumps(result, indent=2))
    
    # Prueba 5: Consulta de mantenimientos
    print("\nPrueba 5: Consulta de mantenimientos")
    result = await run_agent("dame todos los mantenimientos")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    asyncio.run(test_agent())