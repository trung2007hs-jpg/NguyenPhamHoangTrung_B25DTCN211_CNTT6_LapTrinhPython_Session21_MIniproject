import pytest
from miniproject import calculate_total_electric

def test_case_no_discount():
    """Test trường hợp tổng lượng điện < 50,000 kWh (Chiết khấu 0%)"""
    mock_devices = [
        {'id': 'M01', 'old_index': 1000, 'new_index': 5000},  # Tiêu thụ: 4,000 kWh
        {'id': 'M02', 'old_index': 2000, 'new_index': 8000}   # Tiêu thụ: 6,000 kWh
    ]
    total_kwh, discount, total_vnd = calculate_total_electric(mock_devices)
    assert total_kwh == 10000
    assert discount == 0
    assert total_vnd == 30000000

def test_case_with_discount():
    """Test trường hợp tổng lượng điện >= 50,000 kWh (Chiết khấu 3%)"""
    mock_devices = [
        {'id': 'M01', 'old_index': 0, 'new_index': 40000},  # Tiêu thụ: 40,000 kWh
        {'id': 'M02', 'old_index': 0, 'new_index': 20000}   # Tiêu thụ: 20,000 kWh
    ]
    total_kwh, discount, total_vnd = calculate_total_electric(mock_devices)
    assert total_kwh == 60000
    assert discount == 3
    assert total_vnd == 174600000

def test_case_empty_devices():
    """Test trường hợp hệ thống trống"""
    mock_devices = []
    total_kwh, discount, total_vnd = calculate_total_electric(mock_devices)
    
    assert total_kwh == 0
    assert discount == 0
    assert total_vnd == 0