# input() and type conversion

Topic: `01-basics`. New tips on this topic get added here.

## input(): ask the user for a value

`input()` shows a prompt, waits for the user to type, and gives back what they typed:

```python
env = input("Which environment? ")
print(f"Deploying to {env}")
```

Running it:

```
Which environment? staging
Deploying to staging
```

## The catch: input() always gives back a str

Even if the user types `3`, you get the text `"3"`, not the number 3:

```python
replicas = input("How many replicas? ")   # user types 3
print(type(replicas))                     # <class 'str'>
print(replicas + replicas)                # 33   (text joined, not added!)
```

## Converting between types

| Function  | Converts to | Example               | Result  |
|-----------|-------------|-----------------------|---------|
| `int()`   | whole number| `int("3")`            | `3`     |
| `float()` | decimal     | `float("7.5")`        | `7.5`   |
| `str()`   | text        | `str(443)`            | `"443"` |

Convert right where you read the value:

```python
replicas = int(input("How many replicas? "))   # user types 3
print(replicas + replicas)                     # 6
```

## Maths operators

```python
print(10 + 3)    # 13   add
print(10 - 3)    # 7    subtract
print(10 * 3)    # 30   multiply
print(10 / 3)    # 3.3333333333333335   divide (always gives a float)
print(10 // 3)   # 3    whole-number divide
print(round(10 / 3, 2))   # 3.33   round to 2 decimal places
```

## Worked example: total RAM for a cluster

```python
node_count = int(input("Number of nodes: "))
ram_per_node_gb = float(input("RAM per node (GB): "))
ram_used_gb = float(input("RAM in use across cluster (GB): "))

total_ram_gb = node_count * ram_per_node_gb
percent_used = ram_used_gb / total_ram_gb * 100

print(f"Cluster RAM: {total_ram_gb} GB")
print(f"In use: {round(percent_used, 1)}%")
```

Running it:

```
Number of nodes: 3
RAM per node (GB): 16
RAM in use across cluster (GB): 20
Cluster RAM: 48.0 GB
In use: 41.7%
```

## Gotchas

- `input()` always returns a `str`. Convert before doing maths.
- `int("7.5")` is an error (`ValueError`). Use `float()` for anything that might have a decimal.
- `int("abc")` is also a `ValueError`. Topic `05-errors-and-logging` covers handling bad input gracefully.
- `/` always gives a float, even `10 / 2` gives `5.0`.

## Exercise

`01-basics/disk_check.py`.
