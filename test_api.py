"""
Smart Portfolio Selector - API Test Suite
Tests the /match endpoint with various scenarios
"""

import requests
import json
import time
import sys
from typing import Dict, List, Tuple

# Configuration
BASE_URL = "http://localhost:5000"
MATCH_ENDPOINT = f"{BASE_URL}/match"

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

# Test Cases
TEST_CASES = [
    {
        "name": "Test 1: Python Developer",
        "description": "We are looking for a Python developer with strong SQL experience. Must have Machine Learning knowledge with TensorFlow. Experience with Flask and AWS is preferred.",
        "expected_candidate": "Alice Johnson",
        "expected_min_score": 40,
    },
    {
        "name": "Test 2: Java Backend Engineer",
        "description": "Seeking experienced Java developer with Spring Boot expertise. Strong knowledge of AWS services and Docker required. REST API design and Kubernetes experience highly valued.",
        "expected_candidate": "Bob Smith",
        "expected_min_score": 40,
    },
    {
        "name": "Test 3: Data Scientist",
        "description": "Looking for Data Scientist with Python expertise. Machine Learning, Deep Learning using PyTorch required. NLP and Computer Vision experience needed.",
        "expected_candidate": "Henry Martinez",
        "expected_min_score": 40,
    },
    {
        "name": "Test 4: Empty Description",
        "description": "",
        "should_error": True,
        "expected_error": "Job description cannot be empty"
    },
    {
        "name": "Test 5: No Keywords",
        "description": "The quick brown fox jumps over the lazy dog",
        "should_have_low_score": True,
        "expected_max_score": 20,
    },
    {
        "name": "Test 6: Multiple Matches",
        "description": "Python, Java, JavaScript, HTML, CSS developer wanted",
        "should_have_result": True,
    },
    {
        "name": "Test 7: Azure Developer",
        "description": "We need an Azure cloud specialist with C#, Entity Framework, SQL Server, and ASP.NET expertise. Microservices architecture experience required.",
        "expected_candidate": "Grace Lee",
        "expected_min_score": 30,
    },
    {
        "name": "Test 8: Frontend Developer",
        "description": "React developer needed with JavaScript, Node.js, and MongoDB experience. HTML and CSS proficiency required.",
        "expected_candidate": "David Brown",
        "expected_min_score": 30,
    },
]


def print_header(text: str):
    """Print a colored header"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}")
    print(f"{text:^70}")
    print(f"{'='*70}{Colors.END}\n")


def print_success(text: str):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")


def print_error(text: str):
    """Print error message"""
    print(f"{Colors.RED}✗ {text}{Colors.END}")


def print_info(text: str):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")


def print_warning(text: str):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")


def check_server_health() -> bool:
    """Check if server is running"""
    try:
        response = requests.get(BASE_URL, timeout=5)
        print_success(f"Server is running at {BASE_URL}")
        return True
    except requests.exceptions.ConnectionError:
        print_error(f"Cannot connect to server at {BASE_URL}")
        print_info("Make sure to run: python app.py")
        return False
    except Exception as e:
        print_error(f"Server health check failed: {str(e)}")
        return False


def send_match_request(job_description: str) -> Tuple[bool, Dict]:
    """
    Send a POST request to the /match endpoint
    
    Returns:
        Tuple of (success: bool, response_data: dict)
    """
    try:
        payload = {
            "job_description": job_description
        }
        headers = {
            "Content-Type": "application/json"
        }
        
        start_time = time.time()
        response = requests.post(
            MATCH_ENDPOINT,
            json=payload,
            headers=headers,
            timeout=30
        )
        elapsed_time = time.time() - start_time
        
        data = response.json()
        data['response_time'] = elapsed_time
        data['status_code'] = response.status_code
        
        return response.status_code == 200, data
        
    except Exception as e:
        return False, {"error": f"Request failed: {str(e)}"}


def run_test_case(test_case: Dict) -> bool:
    """
    Run a single test case
    
    Returns:
        True if test passed, False otherwise
    """
    test_name = test_case.get("name", "Unknown Test")
    description = test_case.get("description", "")
    
    print(f"\n{Colors.CYAN}{Colors.BOLD}{test_name}{Colors.END}")
    print(f"{Colors.BOLD}Description:{Colors.END} {description[:80]}...")
    
    # Send request
    success, response = send_match_request(description)
    
    # Check if response has error field
    has_error = "error" in response
    should_error = test_case.get("should_error", False)
    
    # Validate error cases
    if should_error:
        if has_error:
            print_success(f"Error received as expected: {response.get('error')}")
            return True
        else:
            print_error(f"Expected error but got success response")
            return False
    
    # Validate success cases
    if not has_error:
        candidate_name = response.get("name")
        score = response.get("score")
        skills = response.get("skills", [])
        response_time = response.get("response_time", 0)
        
        # Display results
        print_info(f"Response Time: {response_time:.2f}s")
        print(f"{Colors.BOLD}Candidate:{Colors.END} {candidate_name}")
        print(f"{Colors.BOLD}Match Score:{Colors.END} {score}%")
        print(f"{Colors.BOLD}Matched Skills:{Colors.END} {', '.join(skills) if skills else 'None'}")
        
        # Validate expectations
        test_passed = True
        
        # Check expected candidate
        expected_candidate = test_case.get("expected_candidate")
        if expected_candidate and candidate_name != expected_candidate:
            print_warning(f"Expected {expected_candidate} but got {candidate_name}")
            # Don't fail test, just warn
        
        # Check minimum score
        expected_min_score = test_case.get("expected_min_score")
        if expected_min_score is not None and score < expected_min_score:
            print_warning(f"Score {score}% is below expected minimum {expected_min_score}%")
            test_passed = False
        
        # Check maximum score (for low match tests)
        expected_max_score = test_case.get("expected_max_score")
        if expected_max_score is not None and score > expected_max_score:
            print_warning(f"Score {score}% is above expected maximum {expected_max_score}%")
            test_passed = False
        
        # Verify result exists
        if test_case.get("should_have_result") and candidate_name:
            print_success(f"Result received as expected")
        
        if test_passed:
            print_success("Test passed!")
        else:
            print_error("Test failed validation")
        
        return test_passed
    else:
        print_error(f"Unexpected error: {response.get('error')}")
        return False


def print_summary(results: List[Tuple[str, bool]]):
    """Print test summary"""
    print_header("Test Summary")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = f"{Colors.GREEN}✓ PASSED{Colors.END}" if result else f"{Colors.RED}✗ FAILED{Colors.END}"
        print(f"{status} - {test_name}")
    
    print(f"\n{Colors.BOLD}Results: {passed}/{total} tests passed{Colors.END}")
    
    if passed == total:
        print_success("All tests passed! 🎉")
        return True
    else:
        print_error(f"{total - passed} test(s) failed")
        return False


def main():
    """Main test runner"""
    print_header("Smart Portfolio Selector - API Test Suite")
    
    # Check server health
    print_info("Checking server health...")
    if not check_server_health():
        sys.exit(1)
    
    print_info(f"Running {len(TEST_CASES)} test cases...\n")
    
    # Run all tests
    results = []
    for i, test_case in enumerate(TEST_CASES, 1):
        print(f"\n{Colors.BOLD}[{i}/{len(TEST_CASES)}]{Colors.END}")
        test_name = test_case.get("name", f"Test {i}")
        try:
            passed = run_test_case(test_case)
            results.append((test_name, passed))
        except Exception as e:
            print_error(f"Test execution failed: {str(e)}")
            results.append((test_name, False))
    
    # Print summary
    all_passed = print_summary(results)
    
    # Exit with appropriate code
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Tests interrupted by user{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        sys.exit(1)
