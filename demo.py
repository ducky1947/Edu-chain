#!/usr/bin/env python3
"""
Demonstration script for the Educational Certificate Blockchain System.
This script shows all the key features of the blockchain system.
"""

from blockchain import Blockchain, Block
import time
import json

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def print_section(title):
    """Print a formatted section header."""
    print(f"\n🔹 {title}")
    print("-" * 40)

def demonstrate_blockchain():
    """Demonstrate the blockchain functionality."""
    
    print_header("🎓 EDUCATIONAL CERTIFICATE BLOCKCHAIN DEMONSTRATION")
    
    print("This demonstration will showcase all the key features of our")
    print("blockchain system for storing and verifying academic certificates.")
    input("\nPress Enter to continue...")
    
    # Initialize blockchain
    print_section("1. INITIALIZING BLOCKCHAIN")
    blockchain = Blockchain()
    print("✅ Blockchain initialized with genesis block")
    print(f"📊 Initial chain length: {len(blockchain.chain)} block(s)")
    
    time.sleep(1)
    
    # Add sample certificates
    print_section("2. ADDING CERTIFICATES TO BLOCKCHAIN")
    
    sample_certificates = [
        ("Alice Johnson", "Computer Science", "A+", "MIT University", 2023),
        ("Bob Smith", "Mathematics", "A", "Harvard University", 2023),
        ("Carol Davis", "Physics", "B+", "Stanford University", 2022),
        ("David Wilson", "Chemistry", "A-", "UCLA", 2022),
        ("Emma Brown", "Biology", "A", "Cambridge University", 2023),
        ("Frank Miller", "Engineering", "B", "ETH Zurich", 2021)
    ]
    
    for i, (student, course, grade, institution, year) in enumerate(sample_certificates, 1):
        print(f"\n📜 Adding certificate {i}/6:")
        print(f"   Student: {student}")
        print(f"   Course: {course}")
        print(f"   Grade: {grade}")
        print(f"   Institution: {institution}")
        print(f"   Year: {year}")
        
        success = blockchain.add_certificate(student, course, grade, institution, year)
        
        if success:
            latest_block = blockchain.get_latest_block()
            print(f"   ✅ Added successfully! Block hash: {latest_block.hash[:16]}...")
        else:
            print(f"   ❌ Failed to add certificate!")
        
        time.sleep(0.5)
    
    print(f"\n📊 Total certificates added: {len(blockchain.get_all_certificates())}")
    
    # Demonstrate search functionality
    print_section("3. SEARCHING CERTIFICATES")
    
    search_queries = ["Alice Johnson", "bob smith", "Carol Davis", "Nonexistent Student"]
    
    for query in search_queries:
        print(f"\n🔍 Searching for: '{query}'")
        results = blockchain.search_certificates_by_student(query)
        
        if results:
            print(f"   ✅ Found {len(results)} certificate(s):")
            for cert in results:
                print(f"      📚 {cert.course_name} - Grade: {cert.grade}")
                print(f"      🏫 {cert.issued_by} ({cert.year_of_issue})")
        else:
            print("   ❌ No certificates found")
        
        time.sleep(1)
    
    # Display blockchain information
    print_section("4. BLOCKCHAIN INFORMATION")
    
    info = blockchain.get_chain_info()
    print(f"📊 Total blocks: {info['total_blocks']}")
    print(f"📜 Total certificates: {info['total_certificates']}")
    print(f"🔒 Chain validity: {'✅ Valid' if info['is_valid'] else '❌ Invalid'}")
    print(f"🔗 Latest block hash: {info['latest_block_hash'][:32]}...")
    
    time.sleep(2)
    
    # Demonstrate integrity verification
    print_section("5. BLOCKCHAIN INTEGRITY VERIFICATION")
    
    print("🔒 Verifying blockchain integrity...")
    is_valid = blockchain.is_chain_valid()
    
    if is_valid:
        print("✅ Blockchain integrity verified! All blocks are valid.")
    else:
        print("❌ Blockchain integrity compromised!")
    
    # Show detailed verification
    print("\n📋 Block-by-block verification:")
    for i in range(len(blockchain.chain)):
        block = blockchain.chain[i]
        hash_valid = block.hash == block.calculate_hash()
        
        if i == 0:
            print(f"   Block {i} (Genesis): {'✅' if hash_valid else '❌'}")
        else:
            link_valid = block.previous_hash == blockchain.chain[i-1].hash
            overall_valid = hash_valid and link_valid
            print(f"   Block {i} ({block.student_name}): {'✅' if overall_valid else '❌'}")
    
    time.sleep(2)
    
    # Demonstrate tampering detection
    print_section("6. TAMPERING DETECTION DEMONSTRATION")
    
    print("🕵️ Let's demonstrate tampering detection...")
    print("Original blockchain is valid:", blockchain.is_chain_valid())
    
    # Tamper with a certificate
    original_grade = blockchain.chain[2].grade
    blockchain.chain[2].grade = "F"  # Change grade from original to F
    
    print(f"\n🚨 Simulating tampering: Changed grade to 'F'")
    print("Checking blockchain validity after tampering...")
    
    is_valid_after_tampering = blockchain.is_chain_valid()
    print(f"Blockchain valid after tampering: {'✅ Yes' if is_valid_after_tampering else '❌ No'}")
    
    if not is_valid_after_tampering:
        print("✅ Tampering successfully detected!")
    
    # Restore original data
    blockchain.chain[2].grade = original_grade
    print(f"\n🔧 Restoring original grade: '{original_grade}'")
    print("Blockchain valid after restoration:", blockchain.is_chain_valid())
    
    time.sleep(2)
    
    # Export demonstration
    print_section("7. BLOCKCHAIN EXPORT")
    
    print("💾 Exporting blockchain to JSON format...")
    export_filename = "demo_blockchain_export.json"
    
    success = blockchain.export_to_json(export_filename)
    
    if success:
        print(f"✅ Blockchain exported successfully to '{export_filename}'")
        
        # Show file size
        import os
        file_size = os.path.getsize(export_filename)
        print(f"📁 File size: {file_size} bytes")
        
        # Preview exported data
        with open(export_filename, 'r') as f:
            exported_data = json.load(f)
        
        print(f"📊 Exported {len(exported_data)} blocks")
        print("📋 First block preview:")
        print(f"   Student: {exported_data[1]['student_name']}")  # Skip genesis block
        print(f"   Course: {exported_data[1]['course_name']}")
        print(f"   Hash: {exported_data[1]['hash'][:32]}...")
        
    else:
        print("❌ Export failed!")
    
    time.sleep(2)
    
    # Summary
    print_section("8. DEMONSTRATION SUMMARY")
    
    print("🎉 Demonstration completed successfully!")
    print("\nKey features demonstrated:")
    print("✅ Blockchain initialization with genesis block")
    print("✅ Certificate addition with automatic hashing")
    print("✅ Certificate search (case-insensitive)")
    print("✅ Blockchain integrity verification")
    print("✅ Tampering detection and prevention")
    print("✅ JSON export functionality")
    
    print("\n🚀 The blockchain system is ready for use!")
    print("\nTo use the system interactively:")
    print("• Run 'python main.py' for the launcher menu")
    print("• Run 'python console_app.py' for console interface")
    print("• Run 'python gui_app.py' for graphical interface")
    
    # Clean up demo file
    try:
        import os
        os.remove(export_filename)
        print(f"\n🧹 Cleaned up demo file: {export_filename}")
    except:
        pass
    
    print_header("🎓 DEMONSTRATION COMPLETE")

if __name__ == "__main__":
    try:
        demonstrate_blockchain()
    except KeyboardInterrupt:
        print("\n\n👋 Demonstration interrupted by user.")
    except Exception as e:
        print(f"\n❌ An error occurred during demonstration: {e}")
        import traceback
        traceback.print_exc()
