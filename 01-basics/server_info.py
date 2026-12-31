"""
Lesson: Variables, types and print()
Topic:  01-basics
Notes:  notes/variables-and-types.md

What this file practises
    Storing facts about a server in variables, printing them with labels,
    and checking which type Python gave each one.

Key ideas
    - A variable is a name that points at a value: cpu_cores = 4
    - Python works out the type from how you write the value:
          "Joe01"  str    text, always in quotes
          4        int    whole number
          7.5      float  number with a decimal point
          True     bool   True or False, capital letter, no quotes
    - type(x) tells you the type of x.
    - print(a, b) prints both, with a space between them.

Why it matters
    The type decides what you can do with a value. 4 + 4 is 8, but
    "4" + "4" is "44". Config files and user input often arrive as text.

Watch out for
    - An IP address is a str. It has several dots, so it isn't a number.
    - Quotes win: "5432" is a str and "False" is a str.

Check yourself
    What would type("7.5") print, and why?
"""

hostname = "Joe01"
ip = "192.168.1.1"
cpu_cores = 4
ram_gb = 7.5
is_production = True

print("Hostname is", hostname , "which have the following compute details")
print("IP Address =", ip)
print("CPU Cores =", cpu_cores)
print("RAM (GB) =", ram_gb)
print("Prod Environment =", is_production)

print("cpu type =", type(cpu_cores))
print("ram type =", type(ram_gb))
print("hostname type =", type(hostname))
print("ip type =", type(ip))
print("is_production type =", type(is_production))  
