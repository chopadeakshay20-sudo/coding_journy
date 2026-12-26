import psutil
import platform
print("pricessor :",platform.processor)
print("architecture :",platform.machine)
print("physical coece :",psutil.cpu_count(logical=False))
print("logical coece :",psutil.cpu_count(logical=True))