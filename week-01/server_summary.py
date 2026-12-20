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
