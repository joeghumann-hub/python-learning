"""
Lesson: Strings and f-strings
Topic:  01-basics
Notes:  notes/strings-and-f-strings.md

What this file practises
    Cleaning up messy text, then building one readable summary line.

Key ideas
    - An f-string puts values inside text: f"ip: {ip_address}"
    - A method is a function attached to a value, called with a dot:
          .strip()   removes spaces at both ends
          .lower()   makes it lowercase
          .upper()   makes it uppercase
    - Methods can be chained and run left to right: text.strip().lower()
    - len(text) counts the characters.

Why it matters
    Values from users, files and APIs often have stray spaces or mixed case.
    "JOE01 " and "joe01" are different strings to Python, so clean first
    and compare second.

Watch out for
    - Methods return a new string and leave the original alone. Save the
      result in a variable or it is lost.
    - Without the f, Python prints the braces: "{ip_address}".
    - Count characters with len(text), not text.count("").

Check yourself
    After line "clean_hostname = ..." runs, what does raw_hostname contain?
"""

raw_hostname = "  JOE01-Web  "
env = "prod"
ip_address = "192.168.1.1"
cpu_cores = 4
ram_gb = 7.5

clean_env = env.strip().upper()
clean_hostname = raw_hostname.strip().lower()
print(clean_hostname)
print(clean_env)

print(f"hostname: {clean_hostname} | ip: {ip_address} | cpu cores: {cpu_cores} | ram: {ram_gb} GB | environment: {clean_env}")
print(f"Hostname length: {len(clean_hostname)}")
