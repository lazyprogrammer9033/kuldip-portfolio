#!/usr/bin/env python3

import requests
import json
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
frontend_env_path = Path("/app/frontend/.env")
if frontend_env_path.exists():
    load_dotenv(frontend_env_path)

# Get base URL from frontend .env
BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'http://localhost:8001')
API_BASE_URL = f"{BASE_URL}/api"

print(f"Testing backend at: {API_BASE_URL}")

def test_root_endpoint():
    """Test the root API endpoint"""
    print("\n=== Testing Root Endpoint ===")
    try:
        response = requests.get(f"{API_BASE_URL}/")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200 and response.json().get('message') == 'Hello World':
            print("✅ Root endpoint test PASSED")
            return True
        else:
            print("❌ Root endpoint test FAILED")
            return False
    except Exception as e:
        print(f"❌ Root endpoint test FAILED with error: {e}")
        return False

def test_valid_contact_submission():
    """Test valid contact form submission"""
    print("\n=== Testing Valid Contact Submission ===")
    test_data = {
        "name": "John Doe", 
        "email": "john@example.com", 
        "message": "I would like to discuss IT consulting opportunities"
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/contact", json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            data = response.json()
            if (data.get('success') is True and 
                data.get('message') and 
                data.get('submission_id')):
                print("✅ Valid contact submission test PASSED")
                return True, data.get('submission_id')
            else:
                print("❌ Valid contact submission test FAILED - Missing required fields")
                return False, None
        else:
            print("❌ Valid contact submission test FAILED")
            return False, None
    except Exception as e:
        print(f"❌ Valid contact submission test FAILED with error: {e}")
        return False, None

def test_empty_name():
    """Test contact form with empty name"""
    print("\n=== Testing Empty Name Validation ===")
    test_data = {
        "name": "", 
        "email": "test@example.com", 
        "message": "Test message"
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/contact", json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 422:
            print("✅ Empty name validation test PASSED")
            return True
        else:
            print("❌ Empty name validation test FAILED - Should return 422")
            return False
    except Exception as e:
        print(f"❌ Empty name validation test FAILED with error: {e}")
        return False

def test_invalid_email():
    """Test contact form with invalid email"""
    print("\n=== Testing Invalid Email Validation ===")
    test_data = {
        "name": "Test User", 
        "email": "notanemail", 
        "message": "Test message"
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/contact", json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 422:
            print("✅ Invalid email validation test PASSED")
            return True
        else:
            print("❌ Invalid email validation test FAILED - Should return 422")
            return False
    except Exception as e:
        print(f"❌ Invalid email validation test FAILED with error: {e}")
        return False

def test_empty_message():
    """Test contact form with empty message"""
    print("\n=== Testing Empty Message Validation ===")
    test_data = {
        "name": "Test User", 
        "email": "test@example.com", 
        "message": ""
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/contact", json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 422:
            print("✅ Empty message validation test PASSED")
            return True
        else:
            print("❌ Empty message validation test FAILED - Should return 422")
            return False
    except Exception as e:
        print(f"❌ Empty message validation test FAILED with error: {e}")
        return False

def test_get_contact_submissions():
    """Test getting all contact submissions (admin endpoint)"""
    print("\n=== Testing Get Contact Submissions ===")
    try:
        response = requests.get(f"{API_BASE_URL}/contact/submissions")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Number of submissions retrieved: {len(data)}")
            if len(data) > 0:
                print("Sample submission structure:")
                print(json.dumps(data[0], indent=2, default=str))
            print("✅ Get contact submissions test PASSED")
            return True
        else:
            print(f"Response: {response.json()}")
            print("❌ Get contact submissions test FAILED")
            return False
    except Exception as e:
        print(f"❌ Get contact submissions test FAILED with error: {e}")
        return False

def run_all_tests():
    """Run all backend tests"""
    print("=" * 60)
    print("BACKEND CONTACT FORM API TESTS")
    print("=" * 60)
    
    test_results = []
    
    # Test 1: Root endpoint
    test_results.append(("Root Endpoint", test_root_endpoint()))
    
    # Test 2: Valid submission
    valid_test_result, submission_id = test_valid_contact_submission()
    test_results.append(("Valid Contact Submission", valid_test_result))
    
    # Test 3: Empty name validation
    test_results.append(("Empty Name Validation", test_empty_name()))
    
    # Test 4: Invalid email validation  
    test_results.append(("Invalid Email Validation", test_invalid_email()))
    
    # Test 5: Empty message validation
    test_results.append(("Empty Message Validation", test_empty_message()))
    
    # Test 6: Get submissions (admin)
    test_results.append(("Get Contact Submissions", test_get_contact_submissions()))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST RESULTS SUMMARY")
    print("=" * 60)
    
    passed_count = 0
    failed_tests = []
    
    for test_name, result in test_results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
        if result:
            passed_count += 1
        else:
            failed_tests.append(test_name)
    
    print(f"\nOverall: {passed_count}/{len(test_results)} tests passed")
    
    if failed_tests:
        print(f"Failed tests: {', '.join(failed_tests)}")
    
    return passed_count == len(test_results), test_results

if __name__ == "__main__":
    success, results = run_all_tests()
    if not success:
        exit(1)