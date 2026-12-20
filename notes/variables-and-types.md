# Variables, types and print()

First covered: week 1. New tips on this topic get added here.

## Variables

A variable is a name that points at a value. Create one with `=`:

```python
env = "staging"
replicas = 3
```

Name variables for exactly what they hold: `cpu_cores` is clearer than `cpu`.
Use lowercase with underscores (`ram_gb`, `is_production`).

## The four basic types

| Type    | Example         | How to spot it        |
|---------|-----------------|-----------------------|
| `str`   | `"orders-db"`   | in quotes             |
| `int`   | `5432`          | whole number          |
| `float` | `20.5`          | has a decimal point   |
| `bool`  | `True`, `False` | capital letter, no quotes |

`type(x)` tells you which type a value is.

## print()

`print()` shows things on screen. Separate several items with commas and Python adds a space between them.

## Worked example

```python
db_name = "orders-db"
port = 5432
storage_gb = 20.5
is_replica = False

print("Database:", db_name)
print("Port:", port)
print("Storage (GB):", storage_gb)
print("Replica:", is_replica)

print(type(db_name))
print(type(port))
print(type(storage_gb))
print(type(is_replica))
```

Output:

```
Database: orders-db
Port: 5432
Storage (GB): 20.5
Replica: False
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

## Gotchas

- Quotes win: `"5432"` is a `str`, not an `int`. `"False"` is a `str`, not a `bool`.
  This matters later when reading config files, where everything arrives as text.
- An IP address like `192.168.1.1` is a `str`. It has several dots, so it isn't a number.
- Style (PEP 8): put the comma right after a value, `print("Host:", hostname)`, not `hostname ,`.

## Exercise

Week 1: `week-01/server_info.py`: variables for a pretend server (hostname, IP, CPU cores, RAM, in production),
print each with a label, then print the type of each.
