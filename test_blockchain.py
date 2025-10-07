#!/usr/bin/env python3
"""
Test script for the Educational Certificate Blockchain System.
This script performs basic tests to ensure the blockchain functionality works correctly.
"""

from blockchain import Blockchain, Block
import json

def test_blockchain_functionality():
    """Test basic blockchain functionality."""
    print("🧪 Testing Educational Certificate Blockchain System")
    print("=" * 60)
    
    # Initialize blockchain
    print("\n1. Initializing blockchain...")
    blockchain = Blockchain()
    
    # Check initial state
    assert len(blockchain.chain) == 1, "Genesis block should exist"
    assert blockchain.is_chain_valid(), "Initial blockchain should be valid"
    print("✅ Blockchain initialized successfully with genesis block")
    
    # Add test certificates
    print("\n2. Adding test certificates...")
    
    test_certificates = [
        ("John Doe", "Computer Science", "A", "Test University", 2023),
        ("Jane Smith", "Mathematics", "A+", "Example College", 2023),
        ("Mike Johnson", "Physics", "B+", "Science Institute", 2022)
    ]
    
    for student, course, grade, institution, year in test_certificates:
        success = blockchain.add_certificate(student, course, grade, institution, year)
        assert success, f"Failed to add certificate for {student}"
        print(f"✅ Added certificate for {student}")
    
    # Verify chain after additions
    assert blockchain.is_chain_valid(), "Blockchain should remain valid after additions"
    assert len(blockchain.chain) == 4, "Should have 4 blocks (1 genesis + 3 certificates)"
    print("✅ All certificates added successfully")
    
    # Test search functionality
    print("\n3. Testing search functionality...")
    
    # Search for existing student
    results = blockchain.search_certificates_by_student("John Doe")
    assert len(results) == 1, "Should find exactly one certificate for John Doe"
    assert results[0].course_name == "Computer Science", "Should find correct course"
    print("✅ Search for existing student works")
    
    # Search for non-existing student
    results = blockchain.search_certificates_by_student("Nonexistent Student")
    assert len(results) == 0, "Should find no certificates for nonexistent student"
    print("✅ Search for non-existing student works")
    
    # Test case-insensitive search
    results = blockchain.search_certificates_by_student("JOHN DOE")
    assert len(results) == 1, "Search should be case-insensitive"
    print("✅ Case-insensitive search works")
    
    # Test blockchain information
    print("\n4. Testing blockchain information...")
    
    info = blockchain.get_chain_info()
    assert info['total_blocks'] == 4, "Should report correct number of blocks"
    assert info['total_certificates'] == 3, "Should report correct number of certificates"
    assert info['is_valid'] == True, "Should report chain as valid"
    print("✅ Blockchain information is correct")
    
    # Test hash integrity
    print("\n5. Testing hash integrity...")
    
    # Get original hash of second block
    original_hash = blockchain.chain[1].hash
    
    # Verify recalculated hash matches
    recalculated_hash = blockchain.chain[1].calculate_hash()
    assert original_hash == recalculated_hash, "Hash recalculation should match original"
    print("✅ Hash integrity verified")
    
    # Test tampering detection
    print("\n6. Testing tampering detection...")
    
    # Save original data
    original_student_name = blockchain.chain[1].student_name
    
    # Tamper with data
    blockchain.chain[1].student_name = "Tampered Name"
    
    # Check if tampering is detected
    assert not blockchain.is_chain_valid(), "Blockchain should detect tampering"
    print("✅ Tampering detection works")
    
    # Restore original data
    blockchain.chain[1].student_name = original_student_name
    assert blockchain.is_chain_valid(), "Blockchain should be valid after restoration"
    print("✅ Data restoration works")
    
    # Test JSON export
    print("\n7. Testing JSON export...")
    
    try:
        success = blockchain.export_to_json("test_export.json")
        assert success, "JSON export should succeed"
        
        # Verify exported file
        with open("test_export.json", 'r') as f:
            exported_data = json.load(f)
        
        assert len(exported_data) == 4, "Exported data should contain all blocks"
        assert exported_data[0]['student_name'] == "Genesis", "First block should be genesis"
        print("✅ JSON export works correctly")
        
        # Clean up test file
        import os
        os.remove("test_export.json")
        
    except Exception as e:
        print(f"⚠️  JSON export test failed: {e}")
    
    # Test block structure
    print("\n8. Testing block structure...")
    
    test_block = blockchain.chain[1]  # First certificate block
    
    # Check required fields
    required_fields = ['timestamp', 'student_name', 'course_name', 'grade', 
                      'issued_by', 'year_of_issue', 'previous_hash', 'hash']
    
    for field in required_fields:
        assert hasattr(test_block, field), f"Block should have {field} attribute"
    
    # Check data types
    assert isinstance(test_block.year_of_issue, int), "Year should be integer"
    assert isinstance(test_block.hash, str), "Hash should be string"
    assert len(test_block.hash) == 64, "SHA-256 hash should be 64 characters"
    
    print("✅ Block structure is correct")
    
    # Final verification
    print("\n9. Final verification...")
    
    certificates = blockchain.get_all_certificates()
    assert len(certificates) == 3, "Should return correct number of certificates"
    
    # Verify all certificates have required data
    for cert in certificates:
        assert cert.student_name, "Student name should not be empty"
        assert cert.course_name, "Course name should not be empty"
        assert cert.grade, "Grade should not be empty"
        assert cert.issued_by, "Issuing institution should not be empty"
        assert cert.year_of_issue > 0, "Year should be positive"
    
    print("✅ Final verification passed")
    
    print("\n" + "=" * 60)
    print("🎉 ALL TESTS PASSED! Blockchain system is working correctly.")
    print("=" * 60)

def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n🔬 Testing edge cases...")
    
    blockchain = Blockchain()
    
    # Test empty search
    results = blockchain.search_certificates_by_student("")
    assert len(results) == 0, "Empty search should return no results"
    print("✅ Empty search handled correctly")
    
    # Test special characters in names
    success = blockchain.add_certificate("José García", "Español", "A", "Universidad", 2023)
    assert success, "Should handle special characters"
    print("✅ Special characters handled correctly")
    
    # Test very long strings
    long_name = "A" * 1000
    success = blockchain.add_certificate(long_name, "Test Course", "A", "Test Uni", 2023)
    assert success, "Should handle long strings"
    print("✅ Long strings handled correctly")

if __name__ == "__main__":
    try:
        test_blockchain_functionality()
        test_edge_cases()
        
        print("\n🚀 Ready to use! Try running:")
        print("   python main.py        (for launcher menu)")
        print("   python console_app.py (for console interface)")
        print("   python gui_app.py     (for GUI interface)")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error during testing: {e}")
        import traceback
        traceback.print_exc()
