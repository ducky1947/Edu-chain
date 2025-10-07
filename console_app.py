from blockchain import Blockchain, Block
import os
import sys


class BlockchainConsole:
    """Console interface for the Educational Certificate Blockchain."""
    
    def __init__(self):
        """Initialize the console interface."""
        self.blockchain = Blockchain()
        self.running = True
    
    def clear_screen(self):
        """Clear the console screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        """Display the application header."""
        print("=" * 60)
        print("    EDUCATIONAL CERTIFICATE BLOCKCHAIN SYSTEM")
        print("=" * 60)
        print()
    
    def display_menu(self):
        """Display the main menu options."""
        print("📋 MAIN MENU:")
        print("1. 📜 Add New Certificate")
        print("2. 🔍 Search Certificates by Student")
        print("3. 📊 View All Certificates")
        print("4. 🔒 Verify Blockchain Integrity")
        print("5. ℹ️  View Blockchain Information")
        print("6. 💾 Export Blockchain to JSON")
        print("7. 🔗 Display Full Blockchain")
        print("8. ❌ Exit")
        print("-" * 40)
    
    def get_user_input(self, prompt: str) -> str:
        """Get input from user with error handling."""
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\n\n👋 Exiting application...")
            sys.exit(0)
        except EOFError:
            print("\n\n👋 Exiting application...")
            sys.exit(0)
    
    def add_certificate(self):
        """Handle adding a new certificate to the blockchain."""
        print("\n📜 ADD NEW CERTIFICATE")
        print("-" * 30)
        
        try:
            student_name = self.get_user_input("👤 Enter student name: ")
            if not student_name:
                print("❌ Student name cannot be empty!")
                return
            
            course_name = self.get_user_input("📚 Enter course name: ")
            if not course_name:
                print("❌ Course name cannot be empty!")
                return
            
            grade = self.get_user_input("🎓 Enter grade: ")
            if not grade:
                print("❌ Grade cannot be empty!")
                return
            
            issued_by = self.get_user_input("🏫 Enter issuing institution: ")
            if not issued_by:
                print("❌ Issuing institution cannot be empty!")
                return
            
            year_str = self.get_user_input("📅 Enter year of issue: ")
            try:
                year_of_issue = int(year_str)
                if year_of_issue < 1900 or year_of_issue > 2030:
                    print("❌ Please enter a valid year between 1900 and 2030!")
                    return
            except ValueError:
                print("❌ Please enter a valid year!")
                return
            
            # Add certificate to blockchain
            success = self.blockchain.add_certificate(
                student_name, course_name, grade, issued_by, year_of_issue
            )
            
            if success:
                print("\n✅ Certificate added successfully!")
                print(f"🔗 Block hash: {self.blockchain.get_latest_block().hash[:16]}...")
            else:
                print("\n❌ Failed to add certificate!")
                
        except Exception as e:
            print(f"\n❌ Error adding certificate: {e}")
    
    def search_certificates(self):
        """Handle searching for certificates by student name."""
        print("\n🔍 SEARCH CERTIFICATES")
        print("-" * 25)
        
        student_name = self.get_user_input("👤 Enter student name to search: ")
        if not student_name:
            print("❌ Student name cannot be empty!")
            return
        
        certificates = self.blockchain.search_certificates_by_student(student_name)
        
        if certificates:
            print(f"\n📋 Found {len(certificates)} certificate(s) for '{student_name}':")
            print("=" * 50)
            
            for i, cert in enumerate(certificates, 1):
                print(f"\n📜 Certificate #{i}:")
                print(f"   📚 Course: {cert.course_name}")
                print(f"   🎓 Grade: {cert.grade}")
                print(f"   🏫 Issued by: {cert.issued_by}")
                print(f"   📅 Year: {cert.year_of_issue}")
                print(f"   🕐 Timestamp: {cert.timestamp}")
                print(f"   🔗 Block Hash: {cert.hash[:16]}...")
        else:
            print(f"\n❌ No certificates found for student '{student_name}'")
    
    def view_all_certificates(self):
        """Display all certificates in the blockchain."""
        print("\n📊 ALL CERTIFICATES")
        print("-" * 20)
        
        certificates = self.blockchain.get_all_certificates()
        
        if certificates:
            print(f"Total certificates: {len(certificates)}\n")
            
            for i, cert in enumerate(certificates, 1):
                print(f"📜 Certificate #{i}:")
                print(f"   👤 Student: {cert.student_name}")
                print(f"   📚 Course: {cert.course_name}")
                print(f"   🎓 Grade: {cert.grade}")
                print(f"   🏫 Issued by: {cert.issued_by}")
                print(f"   📅 Year: {cert.year_of_issue}")
                print(f"   🔗 Hash: {cert.hash[:16]}...")
                print()
        else:
            print("❌ No certificates found in the blockchain.")
    
    def verify_integrity(self):
        """Verify the integrity of the blockchain."""
        print("\n🔒 VERIFYING BLOCKCHAIN INTEGRITY")
        print("-" * 35)
        
        is_valid = self.blockchain.is_chain_valid()
        
        if is_valid:
            print("✅ Blockchain integrity verified! The chain is valid.")
        else:
            print("❌ Blockchain integrity compromised! The chain has been tampered with.")
        
        print(f"📊 Total blocks: {len(self.blockchain.chain)}")
    
    def view_blockchain_info(self):
        """Display information about the blockchain."""
        print("\nℹ️  BLOCKCHAIN INFORMATION")
        print("-" * 26)
        
        info = self.blockchain.get_chain_info()
        
        print(f"📊 Total blocks: {info['total_blocks']}")
        print(f"📜 Total certificates: {info['total_certificates']}")
        print(f"🔒 Chain validity: {'✅ Valid' if info['is_valid'] else '❌ Invalid'}")
        print(f"🔗 Latest block hash: {info['latest_block_hash'][:32]}...")
    
    def export_blockchain(self):
        """Export the blockchain to a JSON file."""
        print("\n💾 EXPORT BLOCKCHAIN")
        print("-" * 20)
        
        filename = self.get_user_input("Enter filename (or press Enter for default): ")
        if not filename:
            filename = "blockchain_export.json"
        
        if not filename.endswith('.json'):
            filename += '.json'
        
        success = self.blockchain.export_to_json(filename)
        
        if success:
            print(f"✅ Blockchain exported successfully to '{filename}'!")
        else:
            print(f"❌ Failed to export blockchain to '{filename}'!")
    
    def display_full_blockchain(self):
        """Display the complete blockchain."""
        print("\n🔗 FULL BLOCKCHAIN")
        print("-" * 18)
        
        print("⚠️  This will display all blocks. Continue? (y/N): ", end="")
        confirm = input().strip().lower()
        
        if confirm in ['y', 'yes']:
            print(self.blockchain)
        else:
            print("❌ Operation cancelled.")
    
    def run(self):
        """Main application loop."""
        print("🚀 Starting Educational Certificate Blockchain System...")
        
        # Add some sample certificates for demonstration
        self.blockchain.add_certificate("Alice Johnson", "Computer Science", "A+", "MIT University", 2023)
        self.blockchain.add_certificate("Bob Smith", "Mathematics", "A", "Harvard University", 2023)
        self.blockchain.add_certificate("Carol Davis", "Physics", "B+", "Stanford University", 2022)
        
        while self.running:
            try:
                self.clear_screen()
                self.display_header()
                self.display_menu()
                
                choice = self.get_user_input("👉 Enter your choice (1-8): ")
                
                if choice == '1':
                    self.add_certificate()
                elif choice == '2':
                    self.search_certificates()
                elif choice == '3':
                    self.view_all_certificates()
                elif choice == '4':
                    self.verify_integrity()
                elif choice == '5':
                    self.view_blockchain_info()
                elif choice == '6':
                    self.export_blockchain()
                elif choice == '7':
                    self.display_full_blockchain()
                elif choice == '8':
                    print("\n👋 Thank you for using the Educational Certificate Blockchain System!")
                    self.running = False
                    break
                else:
                    print("\n❌ Invalid choice! Please select a number between 1-8.")
                
                if self.running:
                    input("\n⏸️  Press Enter to continue...")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Exiting application...")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")
                input("\n⏸️  Press Enter to continue...")


if __name__ == "__main__":
    console = BlockchainConsole()
    console.run()
