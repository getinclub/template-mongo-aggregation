import pytest
from aggregation import run_aggregation
import mongomock

def test_run_aggregation():
    client = mongomock.MongoClient()
    collection = client.testdb.orders
    
    # We provide a 'month' field to simplify $group
    collection.insert_many([
        {"order_id": 1, "customer_id": 101, "total": 100, "date": "2025-01-15", "month": "2025-01"},
        {"order_id": 2, "customer_id": 101, "total": 200, "date": "2025-01-20", "month": "2025-01"},
        {"order_id": 3, "customer_id": 102, "total": 150, "date": "2025-01-10", "month": "2025-01"},
        
        {"order_id": 4, "customer_id": 103, "total": 300, "date": "2025-02-05", "month": "2025-02"},
        
        {"order_id": 5, "customer_id": 101, "total": 100, "date": "2024-12-01", "month": "2024-12"} # Should be filtered out
    ])
    
    results = run_aggregation(collection)
    
    assert isinstance(results, list), "Expected a list"
    assert len(results) == 2, f"Expected 2 months (Jan and Feb 2025), got {len(results)}"
    
    # Check sorting
    assert results[0]["_id"] == "2025-01"
    assert results[1]["_id"] == "2025-02"
    
    # Check Jan 2025
    jan = results[0]
    jan_active = jan.get("active_customers")
    if jan_active is None and "unique_customers" in jan:
        jan_active = len(jan["unique_customers"])
        
    assert jan_active == 2, f"Expected 2 active customers in Jan, got {jan_active}"
    assert jan.get("average_order_value") == 150.0, f"Expected avg order 150 in Jan, got {jan.get('average_order_value')}"
    
    # Check Feb 2025
    feb = results[1]
    feb_active = feb.get("active_customers")
    if feb_active is None and "unique_customers" in feb:
        feb_active = len(feb["unique_customers"])
        
    assert feb_active == 1
    assert feb.get("average_order_value") == 300.0
