import asyncio
import json
import pytest
import httpx

API_URL = "http://localhost:8080/AgentIA/query"

@pytest.mark.asyncio
async def test_all_tools():
    """Prueba todas las herramientas de todos los microservicios vía API Gateway (/AgentIA/query)."""
    
    # Lista de consultas para probar todas las herramientas
    queries = [
        # Aviones
        {"category": "Aviones", "name": "GetAvionByIdTool", "query": "dame el avion con id 1"},
        {"category": "Aviones", "name": "GetTotalAvionCountTool", "query": "cuantos aviones hay en total"},
        {"category": "Aviones", "name": "GetAvionesByEstadoTool", "query": "dame los aviones en estado disponible"},
        {"category": "Aviones", "name": "GetAvionesByAerolineaTool", "query": "dame los aviones de la aerolinea Avianca"},
        {"category": "Aviones", "name": "GetAvionesByFechaFabricacionTool", "query": "dame los aviones fabricados en 2018-05-15"},
        
        # Pagos
        {"category": "Pagos", "name": "PagosGetAllTool", "query": "dame todos los pagos"},
        {"category": "Pagos", "name": "PagosGetByIdTool", "query": "dame el pago con id 1"},
        {"category": "Pagos", "name": "PagosBuscarPorEstadoTool", "query": "dame los pagos en estado PENDIENTE"},
        {"category": "Pagos", "name": "PagosBuscarPorReservaTool", "query": "dame los pagos de la reserva 0a517278-4efa-4a43-a78d-d23130a7023c"},
        {"category": "Pagos", "name": "PagosBuscarPorMonedaTool", "query": "dame los pagos en moneda USD"},
        {"category": "Pagos", "name": "PagosBuscarPorMontoTool", "query": "dame los pagos con monto 47.0"},
        {"category": "Pagos", "name": "PagosBuscarPorFechaTool", "query": "dame los pagos de la fecha 2025-10-05"},
        {"category": "Pagos", "name": "PagosBuscarPorMetodoTool", "query": "dame los pagos con método TARJETA"},
        
        # Reservas
        {"category": "Reservas", "name": "ReservasGetAllTool", "query": "dame todas las reservas"},
        {"category": "Reservas", "name": "ReservasGetByIdTool", "query": "dame la reserva con id 0a517278-4efa-4a43-a78d-d23130a7023c"},
        {"category": "Reservas", "name": "ReservasBuscarPorUsuarioTool", "query": "dame las reservas del usuario alice"},
        {"category": "Reservas", "name": "ReservasBuscarPorEstadoTool", "query": "dame las reservas en estado CONFIRMADA"},
        {"category": "Reservas", "name": "ReservasBuscarPorVueloTool", "query": "dame las reservas del vuelo V123"},
        {"category": "Reservas", "name": "ReservasContarTool", "query": "cuantas reservas hay en total"},
        {"category": "Reservas", "name": "ReservasContarPorEstadoTool", "query": "cuantas reservas hay en estado CONFIRMADA"},
        
        # Mantenimientos
        {"category": "Mantenimientos", "name": "MantenimientosGetAllTool", "query": "dame todos los mantenimientos"},
        {"category": "Mantenimientos", "name": "MantenimientosGetByIdTool", "query": "dame el mantenimiento con id 40c7df15-5cbf-422d-8269-0b14d95df0e0"},
        {"category": "Mantenimientos", "name": "MantenimientosPorAvionTool", "query": "dame los mantenimientos del avion AV-100"},
        {"category": "Mantenimientos", "name": "MantenimientosPorEstadoTool", "query": "dame los mantenimientos en estado PE"},
        
        # Usuarios
        {"category": "Usuarios", "name": "UsuariosGetAllTool", "query": "dame todos los usuarios"},
        {"category": "Usuarios", "name": "UsuarioGetByIdTool", "query": "dame el usuario con id 1"},
        {"category": "Usuarios", "name": "UsuariosCountTool", "query": "cuantos usuarios hay en total"},
        {"category": "Usuarios", "name": "UsuariosPorEmailTool", "query": "dame el usuario con email alice@example.com"},
        {"category": "Usuarios", "name": "UsuariosPorCedulaTool", "query": "dame el usuario con cedula 123456789"},
        {"category": "Usuarios", "name": "AdminsGetAllTool", "query": "dame todos los administradores"},
        {"category": "Usuarios", "name": "EmpleadosGetAllTool", "query": "dame todos los empleados"},
        {"category": "Usuarios", "name": "EmpleadosPorCargoTool", "query": "dame los empleados con cargo piloto"},
        {"category": "Usuarios", "name": "PersonasGetAllTool", "query": "dame todas las personas"},

        # --- Creación ---
        {"category": "Aviones", "name": "CreateAvionTool", "query": "crear avion modelo=Airbus A320 capacidad=180 aerolinea=Avianca estado=disponible fecha_fabricacion=2018-05-15"},
        {"category": "Pagos", "name": "PagosCrearTool", "query": "crear pago monto=47.0 fecha=2025-10-05 estado=PENDIENTE moneda=USD reserva=0a517278-4efa-4a43-a78d-d23130a7023c metodo_pago=TARJETA"},
        {"category": "Reservas", "name": "ReservasCrearTool", "query": "crear reserva usuario=alice vuelo=V123 estado=CONFIRMADA numasiento=12A"},
        {"category": "Mantenimientos", "name": "MantenimientosCrearTool", "query": "crear mantenimiento avion_id=AV-100 tipo=preventivo fecha=2025-10-05 responsable=Juan costo=1500.0 estado=PE descripcion=Revision general"}
    ]
    
    results = {}
    
    async with httpx.AsyncClient(timeout=20.0) as client:
        # Ejecutar todas las consultas
        for i, query_info in enumerate(queries):
            category = query_info["category"]
            name = query_info["name"]
            query = query_info["query"]
            
            print(f"\n[{i+1}/{len(queries)}] Probando {category} - {name}")
            print(f"Consulta: '{query}'")
            
            try:
                resp = await client.post(API_URL, json={"consulta": query})
                resp.raise_for_status()
                result = resp.json()
                
                # Guardar resultados
                if category not in results:
                    results[category] = {}
                
                status = "✅ Éxito" if (isinstance(result, dict) and result.get("status") == "success") else "❌ Error"
                results[category][name] = {
                    "status": status,
                    "query": query,
                    "result": result
                }
                
                print(f"Resultado: {status}")
                
            except Exception as e:
                print(f"Error al ejecutar la consulta: {e}")
                if category not in results:
                    results[category] = {}
                results[category][name] = {
                    "status": "❌ Error",
                    "query": query,
                    "error": str(e)
                }
    
    # Generar informe
    print("\n\n===== INFORME DE PRUEBAS =====")
    for category, tools in results.items():
        print(f"\n## {category}")
        for name, data in tools.items():
            print(f"- {name}: {data['status']}")
    
    # Guardar resultados en un archivo JSON
    with open("test_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print("\nResultados guardados en test_results.json")

if __name__ == "__main__":
    asyncio.run(test_all_tools())