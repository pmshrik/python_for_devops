import psutil
threshold = float(input("Enter the threshold:"))
for i in range(5):
	cpu_percent = psutil.cpu_percent(interval=1)
	if cpu_percent > threshold:
		print(f"cpu is unhealthy, cpu usage is {cpu_percent}%")
	else:
		print(f"cpu is healthy, cpu usage is {cpu_percent}%")