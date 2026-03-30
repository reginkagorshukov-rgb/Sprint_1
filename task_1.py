time = '1h 45m,360s,25m,30m 120s,2h 60s'
sum_minutes = 0
time_r = time.replace(' ',',')

for time1 in time_r.split(','):
    minutes=0
    for t in time1:
        if 'h' in t:
            sum_minutes += int(time1.replace('h','')) * 60
        elif 'm' in t:
            sum_minutes += int(time1.replace('m',''))
        elif 's' in t:
            sum_minutes += int(time1.replace('s','')) // 60
sum_minutes += minutes      


print(sum_minutes)