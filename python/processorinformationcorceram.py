import psutil
import platform


print("pricessor :",platform.processor)
print("architecture :",platform.machine)
print("physical coece :",psutil.cpu_count(logical=False))
print("logical coece :",psutil.cpu_count(logical=True))

ram=psutil.virtual_memory()
print("total ram : ",ram.total/(1024**3),"GB")

hdd=psutil.disk_usage("/")
print("total disk size :",hdd.total/(1024**3),"GB")
print("used disk size :",hdd.used/(1024**3),"GB")
print("free disk size :",hdd.free/(1024**3),"GB")