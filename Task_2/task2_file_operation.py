import json

freq = {}
with open("logs.txt", "r") as f :
        for line in f:
            log_type = line.split()[0]
        
            print(log_type)
            
            if log_type in freq:
                freq[log_type] += 1
            else:
                freq[log_type] = 1
                
                
print(freq)

with open("result.json", "w") as f:
    json.dump(freq, f)

print(max(freq, key = freq.get))
