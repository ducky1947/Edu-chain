import hashlib
import json
from datetime import datetime
from typing import Optional, List, Dict


class Block:
    """Represents a single block in the blockchain containing certificate data."""
    
    def __init__(self, student_name: str, course_name: str, grade: str, 
                 issued_by: str, year_of_issue: int, previous_hash: str = "0"):
        """
        Initialize a new block with certificate data.
        
        Args:
            student_name: Name of the student
            course_name: Name of the course
            grade: Grade received
            issued_by: Institution that issued the certificate
            year_of_issue: Year when certificate was issued
            previous_hash: Hash of the previous block
        """
        self.timestamp = datetime.now().isoformat()
        self.student_name = student_name
        self.course_name = course_name
        self.grade = grade
        self.issued_by = issued_by
        self.year_of_issue = year_of_issue
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """Calculate and return the SHA-256 hash of the block."""
        block_string = f"{self.timestamp}{self.student_name}{self.course_name}{self.grade}{self.issued_by}{self.year_of_issue}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def to_dict(self) -> Dict:
        """Convert block to dictionary format."""
        return {
            'timestamp': self.timestamp,
            'student_name': self.student_name,
            'course_name': self.course_name,
            'grade': self.grade,
            'issued_by': self.issued_by,
            'year_of_issue': self.year_of_issue,
            'previous_hash': self.previous_hash,
            'hash': self.hash
        }
    
    def __str__(self) -> str:
        """String representation of the block."""
        return f"""
Block Hash: {self.hash}
Timestamp: {self.timestamp}
Student: {self.student_name}
Course: {self.course_name}
Grade: {self.grade}
Issued by: {self.issued_by}
Year: {self.year_of_issue}
Previous Hash: {self.previous_hash}
"""


class Blockchain:
    """Represents the blockchain for storing academic certificates."""
    
    def __init__(self):
        """Initialize the blockchain with a genesis block."""
        self.chain: List[Block] = []
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the blockchain."""
        genesis_block = Block("Genesis", "Genesis Course", "N/A", "System", 2024, "0")
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        """Return the latest block in the chain."""
        return self.chain[-1]
    
    def add_certificate(self, student_name: str, course_name: str, grade: str, 
                       issued_by: str, year_of_issue: int) -> bool:
        """
        Add a new certificate block to the blockchain.
        
        Args:
            student_name: Name of the student
            course_name: Name of the course
            grade: Grade received
            issued_by: Institution that issued the certificate
            year_of_issue: Year when certificate was issued
            
        Returns:
            True if certificate was added successfully
        """
        try:
            previous_block = self.get_latest_block()
            new_block = Block(student_name, course_name, grade, issued_by, 
                            year_of_issue, previous_block.hash)
            self.chain.append(new_block)
            return True
        except Exception as e:
            print(f"Error adding certificate: {e}")
            return False
    
    def is_chain_valid(self) -> bool:
        """
        Verify the integrity of the blockchain.
        
        Returns:
            True if chain is valid, False otherwise
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if current block's hash is valid
            if current_block.hash != current_block.calculate_hash():
                return False
            
            # Check if current block points to previous block
            if current_block.previous_hash != previous_block.hash:
                return False
        
        return True
    
    def search_certificates_by_student(self, student_name: str) -> List[Block]:
        """
        Search for all certificates belonging to a specific student.
        
        Args:
            student_name: Name of the student to search for
            
        Returns:
            List of blocks containing certificates for the student
        """
        certificates = []
        for block in self.chain[1:]:  # Skip genesis block
            if block.student_name.lower() == student_name.lower():
                certificates.append(block)
        return certificates
    
    def get_all_certificates(self) -> List[Block]:
        """Return all certificate blocks (excluding genesis block)."""
        return self.chain[1:]
    
    def get_chain_info(self) -> Dict:
        """Get information about the blockchain."""
        return {
            'total_blocks': len(self.chain),
            'total_certificates': len(self.chain) - 1,  # Excluding genesis block
            'is_valid': self.is_chain_valid(),
            'latest_block_hash': self.get_latest_block().hash
        }
    
    def export_to_json(self, filename: str = "blockchain_export.json"):
        """Export the blockchain to a JSON file."""
        try:
            chain_data = [block.to_dict() for block in self.chain]
            with open(filename, 'w') as f:
                json.dump(chain_data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error exporting blockchain: {e}")
            return False
    
    def __str__(self) -> str:
        """String representation of the blockchain."""
        result = "=== BLOCKCHAIN ===\n"
        for i, block in enumerate(self.chain):
            result += f"\nBlock {i}:{block}\n"
        return result
