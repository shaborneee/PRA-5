import requests

API_URL = "http://serve-sentiment-env.eba-j29ijjay.us-east-1.elasticbeanstalk.com/predict"

# 4 Test cases (2 fake news, 2 real news)
test_cases = [
    {
        "name": "Fake News 1",
        "text": "BREAKING: Pigs spotted flying over city! Wings growing overnight!",
        "expected": "FAKE"
    },
    {
        "name": "Fake News 2", 
        "text": "URGENT: Zombie apocalypse starting tomorrow! Government warns citizens!",
        "expected": "FAKE"
    },
    {
        "name": "Real News 1",
        "text": "Weather report shows clear blue skies with seasonal changes expected.",
        "expected": "REAL"
    },
    {
        "name": "Real News 2",
        "text": "Raptors basketball team continues training for upcoming season.",
        "expected": "REAL"
    }
]

def test_prediction(test_case):
    try:
        response = requests.post(
            API_URL,
            json={"message": test_case["text"]},
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            predicted = result.get("label", "").upper()
            expected = test_case["expected"].upper()
            
            passed = predicted == expected
            status = "PASS" if passed else "FAIL"
            
            print(f"\n{test_case['name']}: {status}")
            print(f"Input: {test_case['text'][:60]}...")
            print(f"Expected: {expected}")
            print(f"Predicted: {predicted}")
            
            return passed
        else:
            print(f"\n{test_case['name']}: FAIL")
            print(f"HTTP Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"\n{test_case['name']}: FAIL")
        return False

def main():
    print("=" * 70)
    print("UNIT TESTS - Fake News Detector API")
    print("=" * 70)
    print(f"API URL: {API_URL}\n")
    
    results = []
    for test_case in test_cases:
        result = test_prediction(test_case)
        results.append(result)
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    passed = sum(results)
    total = len(results)
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\nAll tests passed!")
    else:
        print(f"\n{total - passed} test(s) failed")

if __name__ == "__main__":
    main()
