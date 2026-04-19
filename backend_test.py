import requests
import sys
import json
from datetime import datetime

class RepairHubAPITester:
    def __init__(self, base_url="https://mesteir-jobs.preview.emergentagent.com"):
        self.base_url = base_url
        self.session_token = None
        self.user_id = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
        else:
            print(f"❌ {name} - FAILED: {details}")
        
        self.test_results.append({
            "test": name,
            "success": success,
            "details": details
        })

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/api/{endpoint}"
        test_headers = {'Content-Type': 'application/json'}
        
        if self.session_token:
            test_headers['Authorization'] = f'Bearer {self.session_token}'
        
        if headers:
            test_headers.update(headers)

        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=test_headers)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=test_headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=test_headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=test_headers)

            success = response.status_code == expected_status
            details = f"Status: {response.status_code}, Expected: {expected_status}"
            
            if not success:
                try:
                    error_data = response.json()
                    details += f", Response: {error_data}"
                except:
                    details += f", Response: {response.text[:200]}"
            
            self.log_test(name, success, details)
            
            if success:
                try:
                    return response.json()
                except:
                    return {}
            return None

        except Exception as e:
            self.log_test(name, False, f"Exception: {str(e)}")
            return None

    def test_root_endpoint(self):
        """Test root API endpoint"""
        return self.run_test("Root API", "GET", "", 200)

    def test_categories_endpoint(self):
        """Test categories endpoint"""
        result = self.run_test("Get Categories", "GET", "categories", 200)
        if result and 'categories' in result:
            print(f"   Found {len(result['categories'])} categories")
            return True
        return False

    def test_counties_endpoint(self):
        """Test counties endpoint"""
        result = self.run_test("Get Counties", "GET", "counties", 200)
        if result and 'counties' in result:
            print(f"   Found {len(result['counties'])} counties")
            return True
        return False

    def test_register(self):
        """Test user registration"""
        # Try to register, but expect it might fail if user exists
        test_data = {
            "email": f"test_{datetime.now().strftime('%H%M%S')}@example.com",
            "password": "test123456",
            "name": "Test User New",
            "phone": "0712345678"
        }
        
        result = self.run_test("User Registration", "POST", "auth/register", 200, test_data)
        if result and 'user' in result and 'session_token' in result:
            self.session_token = result['session_token']
            self.user_id = result['user']['user_id']
            print(f"   Registered user: {result['user']['name']}")
            return True
        return False

    def test_login(self):
        """Test user login"""
        test_data = {
            "email": "test@example.com",
            "password": "test123456"
        }
        
        result = self.run_test("User Login", "POST", "auth/login", 200, test_data)
        if result and 'user' in result and 'session_token' in result:
            self.session_token = result['session_token']
            self.user_id = result['user']['user_id']
            print(f"   Logged in user: {result['user']['name']}")
            return True
        return False

    def test_get_me(self):
        """Test get current user"""
        result = self.run_test("Get Current User", "GET", "auth/me", 200)
        if result and 'user_id' in result:
            print(f"   Current user: {result['name']}")
            return True
        return False

    def test_get_listings(self):
        """Test get listings"""
        result = self.run_test("Get Listings", "GET", "listings", 200)
        if result and 'listings' in result:
            print(f"   Found {len(result['listings'])} listings")
            return True
        return False

    def test_create_listing(self):
        """Test create listing"""
        test_data = {
            "title": "Test Reparatie Teava Sparta",
            "description": "Am nevoie de ajutor pentru repararea unei tevi sparte in baie. Problema a aparut azi dimineata si am nevoie urgent de un specialist.",
            "category": "plumbing",
            "county": "Cluj",
            "city": "Cluj-Napoca",
            "address": "Strada Test 123",
            "latitude": 46.7712,
            "longitude": 23.6236,
            "budget_min": 100,
            "budget_max": 300,
            "listing_type": "request"
        }
        
        result = self.run_test("Create Listing", "POST", "listings", 200, test_data)
        if result and 'id' in result:
            self.listing_id = result['id']
            print(f"   Created listing: {result['title']}")
            return True
        return False

    def test_get_listing_detail(self):
        """Test get listing detail"""
        if not hasattr(self, 'listing_id'):
            self.log_test("Get Listing Detail", False, "No listing ID available")
            return False
            
        result = self.run_test("Get Listing Detail", "GET", f"listings/{self.listing_id}", 200)
        if result and 'id' in result:
            print(f"   Retrieved listing: {result['title']}")
            return True
        return False

    def test_ai_repair_advice(self):
        """Test AI repair advice"""
        test_data = {
            "query": "Cum repar o teava sparta?",
            "context": "Instalatii Sanitare"
        }
        
        result = self.run_test("AI Repair Advice", "POST", "ai/repair-advice", 200, test_data)
        if result and 'response' in result:
            print(f"   AI Response length: {len(result['response'])} characters")
            return True
        return False

    def test_my_listings(self):
        """Test get my listings"""
        result = self.run_test("Get My Listings", "GET", "my-listings", 200)
        if result and 'listings' in result:
            print(f"   Found {len(result['listings'])} user listings")
            return True
        return False

    def test_conversations(self):
        """Test get conversations"""
        result = self.run_test("Get Conversations", "GET", "conversations", 200)
        if result and 'conversations' in result:
            print(f"   Found {len(result['conversations'])} conversations")
            return True
        return False

    def test_logout(self):
        """Test user logout"""
        result = self.run_test("User Logout", "POST", "auth/logout", 200)
        if result is not None:
            self.session_token = None
            self.user_id = None
            return True
        return False

    def run_all_tests(self):
        """Run all API tests"""
        print("🚀 Starting RepairHub Romania API Tests")
        print("=" * 50)
        
        # Test public endpoints first
        self.test_root_endpoint()
        self.test_categories_endpoint()
        self.test_counties_endpoint()
        
        # Test authentication - try register first, then login
        if not self.test_register():
            # If registration fails (user exists), try login
            self.test_login()
        
        # Now test authenticated endpoints
        self.test_get_me()
        self.test_get_listings()
        self.test_create_listing()
        self.test_get_listing_detail()
        self.test_my_listings()
        self.test_ai_repair_advice()
        self.test_conversations()
        
        # Test logout
        self.test_logout()
        
        print("\n" + "=" * 50)
        print(f"📊 Test Results: {self.tests_passed}/{self.tests_run} passed")
        
        if self.tests_passed == self.tests_run:
            print("🎉 All tests passed!")
            return 0
        else:
            print("❌ Some tests failed!")
            return 1

def main():
    tester = RepairHubAPITester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())