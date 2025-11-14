import requests
import time
import csv
import matplotlib.pyplot as plt

API_URL = "http://serve-sentiment-env.eba-j29ijjay.us-east-1.elasticbeanstalk.com/demo"

# 4 test cases: 2 fake news, 2 real news 
test_cases = {
    "fake_news_1": "BREAKING: Pigs spotted flying over city! Wings growing overnight!",
    "fake_news_2": "URGENT: Zombie apocalypse starting tomorrow! Government warns citizens!",
    "real_news_1": "Weather report shows clear blue skies with seasonal changes expected.",
    "real_news_2": "Raptors basketball team continues training for upcoming season."
}

print("API TESTING - Fake News Detector")

all_latencies = {}
all_results = []

# Test each case with 100 API calls
for test_name, text in test_cases.items():
    print(f"\nTesting: {test_name}")
    print(f"Making 100 API calls")
    
    latencies = []
    
    for i in range(1, 101):
        start_time = time.time()
        
        try:
            response = requests.post(API_URL, json={"message": text}, timeout=10)
            latency = (time.time() - start_time) * 1000 
            
            if response.status_code == 200:
                prediction = response.json().get("label", "Error")
            else:
                prediction = f"HTTP_{response.status_code}"
                
        except Exception as e:
            prediction = "Exception"
        
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        all_results.append({
            'test_case': test_name,
            'call_number': i,
            'timestamp': timestamp,
            'latency_ms': f"{latency:.2f}",
            'prediction': prediction
        })
        latencies.append(latency)
    
    all_latencies[test_name] = latencies
    avg_latency = sum(latencies) / len(latencies)
    print(f"Average latency: {avg_latency:.2f} ms")

# Save all results to ONE CSV file
print("\nSaving results to CSV")
with open('api_test_results.csv', 'w', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=['test_case', 'call_number', 'timestamp', 'latency_ms', 'prediction'])
    writer.writeheader()
    writer.writerows(all_results)
print("Saved to: api_test_results.csv")

# Generate boxplot
print("\nGenerating Boxplot")
plt.figure(figsize=(12, 6))
plt.boxplot(all_latencies.values(), tick_labels=all_latencies.keys())
plt.ylabel('Latency (ms)', fontsize=12)
plt.xlabel('Test Case', fontsize=12)
plt.title('API Latency Performance - 100 Calls per Test Case', fontsize=14, fontweight='bold')
plt.xticks(rotation=15, ha='right')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('latency_boxplot.png', dpi=300)
print("Boxplot saved as: latency_boxplot.png")

# Summary
print("SUMMARY")
for test_name, latencies in all_latencies.items():
    avg = sum(latencies) / len(latencies)
    min_lat = min(latencies)
    max_lat = max(latencies)
    print(f"{test_name}:")
    print(f"Average: {avg:.2f} ms | Min: {min_lat:.2f} ms | Max: {max_lat:.2f} ms")

print("\nTesting complete!")
print("CSV file created: api_test_results.csv (400 rows)")
print("Boxplot created: latency_boxplot.png")
