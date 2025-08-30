import requests
import time

BASE_URL = "http://localhost:8000"

def test_endpoint(method, url, data=None, expected_status=200):
    try:
        if method == "GET":
            response = requests.get(url, timeout=5)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=5)
        elif method == "PUT":
            response = requests.put(url, json=data, timeout=5)
        
        success = response.status_code == expected_status
        print(f"{'✅' if success else '❌'} {method} {url} - Status: {response.status_code}")
        return success, response.json() if success else None
    except Exception as e:
        print(f"❌ {method} {url} - Error: {e}")
        return False, None

print("🧪 Testing FastAPI Endpoints...")
print("=" * 50)

# Start server (assuming it's running)
time.sleep(2)

# Test 1: Create supplier
print("\n1. Creating supplier...")
success, supplier = test_endpoint("POST", f"{BASE_URL}/suppliers", {
    "name": "Tech Supplier",
    "email": "tech@supplier.com"
}, 201)

if success:
    supplier_id = supplier["id"]
    print(f"   Supplier ID: {supplier_id}")

# Test 2: Create product with normal stock
print("\n2. Creating product (normal stock)...")
success, product = test_endpoint("POST", f"{BASE_URL}/products", {
    "name": "Laptop",
    "description": "High-performance laptop",
    "category": "Electronics",
    "price": 999.99,
    "stock_quantity": 15,
    "supplier_id": supplier_id
}, 201)

if success:
    product_id = product["id"]
    print(f"   Product ID: {product_id}, Low stock: {product['low_stock']}")

# Test 3: Get all products
print("\n3. Getting all products...")
test_endpoint("GET", f"{BASE_URL}/products")

# Test 4: Get single product
print("\n4. Getting single product...")
test_endpoint("GET", f"{BASE_URL}/products/{product_id}")

# Test 5: Update to low stock
print("\n5. Updating to low stock...")
success, updated = test_endpoint("PUT", f"{BASE_URL}/products/{product_id}/stock", {
    "stock_quantity": 5
}, 200)

if success:
    print(f"   New stock: {updated['stock_quantity']}, Low stock: {updated['low_stock']}")

# Test 6: Test validation - negative price
print("\n6. Testing negative price validation...")
test_endpoint("POST", f"{BASE_URL}/products", {
    "name": "Invalid",
    "category": "Test",
    "price": -10,
    "stock_quantity": 5
}, 422)

# Test 7: Test validation - negative stock
print("\n7. Testing negative stock validation...")
test_endpoint("PUT", f"{BASE_URL}/products/{product_id}/stock", {
    "stock_quantity": -5
}, 422)

# Test 8: Get all suppliers
print("\n8. Getting all suppliers...")
test_endpoint("GET", f"{BASE_URL}/suppliers")

print("\n" + "=" * 50)
print("🎉 All endpoint tests completed!")
print("Visit http://localhost:8000/docs for API documentation")
