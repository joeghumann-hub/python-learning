# Strings and f-strings

First covered: week 1. New tips on this topic get added here.

## f-strings: put variables inside text

Put an `f` before the opening quote, then put any variable inside `{ }`:

```python
service = "nginx"
port = 443
print(f"{service} is listening on port {port}")
```

Output:

```
nginx is listening on port 443
```

Compare with the comma style from lesson 1, `print(service, "is listening on port", port)`.
The f-string gives you full control over spaces and punctuation, and reads like the final sentence.

You can put small expressions inside the braces too:

```python
disk_total_gb = 100
disk_used_gb = 73
print(f"Free space: {disk_total_gb - disk_used_gb} GB")
```

Output: `Free space: 27 GB`

## String methods: tidying text

A method is a function attached to a value, called with a dot. Each returns a **new** string,
the original is unchanged.

```python
raw_name = "  Web-Server-01  "

print(raw_name.strip())          # removes spaces at both ends
print(raw_name.strip().lower())  # methods can be chained
print("prod".upper())
print("db-01".replace("db", "database"))
print(len("db-01"))              # len() counts characters
```

Output:

```
Web-Server-01
web-server-01
PROD
database-01
5
```

Why this matters in DevOps: values from users, files and APIs often have stray spaces or mixed case.
Cleaning them (`.strip().lower()`) before comparing or using them as hostnames avoids subtle bugs.

## Worked example: a log line

```python
level = "warning"
host = "  API-01 "
message = "disk 85% full"

clean_host = host.strip().lower()
print(f"[{level.upper()}] {clean_host}: {message}")
```

Output:

```
[WARNING] api-01: disk 85% full
```

## Gotchas

- Forget the `f` and Python prints the braces literally: `"{port}"` stays `{port}`.
- Methods need the brackets: `name.upper()` not `name.upper`.
- `.strip()` only removes spaces at the ends, not in the middle.
- Strings and numbers can't be joined with `+`: `"port " + 443` is an error. Use an f-string instead.

## Exercise

Week 1: `week-01/server_summary.py`.

## Counting characters: use len(), not .count("")

`.count("x")` counts how many times `"x"` appears in a string. An empty string `""` "appears" at every gap,
before each character and once at the end, so `"joe01-web".count("")` gives 10, not 9.
Off by one, and easy to miss. To count characters, use `len("joe01-web")`, which gives 9.
