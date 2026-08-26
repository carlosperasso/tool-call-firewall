# Tool Call Firewall

[English](README.md) | [Español](README.es.md)

A deterministic policy engine that evaluates tool calls proposed by AI agents and returns `ALLOW`, `DENY`, or `REQUIRE_APPROVAL`.

## Design goals

- Runs locally.
- Uses only the Python standard library.
- Requires no account, external service, or paid API.
- Produces deterministic output for the same input.
- States its limits instead of pretending to prove more than it can.

## Quick start
```bash
python -m pip install -e .
tool-call-firewall examples/call.json examples/policy.json
```
## Policy controls
- Tool allowlists.
- Required and allowed arguments.
- Numeric limits.
- Denied value patterns.
- Human approval thresholds.
## Limits
This is a reference policy engine. It must be integrated before execution and cannot secure a system that bypasses it.
## Author
Carlos Perasso
