# Tool Call Firewall

[English](README.md) | [Español](README.es.md)

Un motor determinista de políticas que evalúa llamadas a herramientas propuestas por agentes de IA y devuelve `ALLOW`, `DENY` o `REQUIRE_APPROVAL`.

## Objetivos de diseño

- Se ejecuta localmente.
- Usa únicamente la biblioteca estándar de Python.
- No requiere cuenta, servicio externo ni API paga.
- Produce una salida determinista para la misma entrada.
- Declara sus límites en lugar de aparentar que demuestra más de lo que puede.

## Inicio rápido
```bash
python -m pip install -e .
tool-call-firewall examples/call.json examples/policy.json
```
## Controles de política
- Listas de herramientas permitidas.
- Argumentos requeridos y permitidos.
- Límites numéricos.
- Patrones de valores bloqueados.
- Umbrales de aprobación humana.
## Límites
Es un motor de referencia. Debe integrarse antes de la ejecución y no puede proteger un sistema que lo omita.
## Autor
Carlos Perasso
