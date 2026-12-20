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
