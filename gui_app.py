import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from blockchain import Blockchain, Block
import json
from datetime import datetime


class BlockchainGUI:
    """GUI application for the Educational Certificate Blockchain."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.blockchain = Blockchain()
        
        # Configure the main window
        self.root.title("Educational Certificate Blockchain System")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Add some sample data for demonstration
        self.add_sample_data()
        
        # Create the GUI components
        self.create_widgets()
        
        # Update the display
        self.update_info_display()
    
    def add_sample_data(self):
        """Add some sample certificates for demonstration."""
        self.blockchain.add_certificate("Alice Johnson", "Computer Science", "A+", "MIT University", 2023)
        self.blockchain.add_certificate("Bob Smith", "Mathematics", "A", "Harvard University", 2023)
        self.blockchain.add_certificate("Carol Davis", "Physics", "B+", "Stanford University", 2022)
        self.blockchain.add_certificate("David Wilson", "Chemistry", "A-", "UCLA", 2022)
    
    def create_widgets(self):
        """Create and arrange all GUI widgets."""
        
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', pady=10)
        title_frame.pack(fill='x')
        
        title_label = tk.Label(
            title_frame, 
            text="🎓 Educational Certificate Blockchain System",
            font=('Arial', 18, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Create tabs
        self.create_add_certificate_tab()
        self.create_search_tab()
        self.create_view_all_tab()
        self.create_blockchain_info_tab()
        self.create_verification_tab()
    
    def create_add_certificate_tab(self):
        """Create the Add Certificate tab."""
        add_frame = ttk.Frame(self.notebook)
        self.notebook.add(add_frame, text="📜 Add Certificate")
        
        # Title
        title_label = tk.Label(add_frame, text="Add New Certificate", font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Input form frame
        form_frame = tk.Frame(add_frame)
        form_frame.pack(pady=20)
        
        # Student name
        tk.Label(form_frame, text="Student Name:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.student_name_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        self.student_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Course name
        tk.Label(form_frame, text="Course Name:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.course_name_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        self.course_name_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Grade
        tk.Label(form_frame, text="Grade:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.grade_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        self.grade_entry.grid(row=2, column=1, padx=5, pady=5)
        
        # Issued by
        tk.Label(form_frame, text="Issued By:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky='e', padx=5, pady=5)
        self.issued_by_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        self.issued_by_entry.grid(row=3, column=1, padx=5, pady=5)
        
        # Year of issue
        tk.Label(form_frame, text="Year of Issue:", font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky='e', padx=5, pady=5)
        self.year_entry = tk.Entry(form_frame, width=30, font=('Arial', 10))
        self.year_entry.grid(row=4, column=1, padx=5, pady=5)
        
        # Add button
        add_button = tk.Button(
            form_frame, 
            text="🔗 Add Certificate to Blockchain",
            command=self.add_certificate,
            bg='#27ae60',
            fg='white',
            font=('Arial', 11, 'bold'),
            pady=5
        )
        add_button.grid(row=5, column=0, columnspan=2, pady=20)
        
        # Clear button
        clear_button = tk.Button(
            form_frame,
            text="🗑️ Clear Form",
            command=self.clear_form,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 10)
        )
        clear_button.grid(row=6, column=0, columnspan=2, pady=5)
        
        # Status label
        self.add_status_label = tk.Label(add_frame, text="", font=('Arial', 10))
        self.add_status_label.pack(pady=10)
    
    def create_search_tab(self):
        """Create the Search Certificates tab."""
        search_frame = ttk.Frame(self.notebook)
        self.notebook.add(search_frame, text="🔍 Search")
        
        # Title
        title_label = tk.Label(search_frame, text="Search Certificates by Student", font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Search input frame
        search_input_frame = tk.Frame(search_frame)
        search_input_frame.pack(pady=10)
        
        tk.Label(search_input_frame, text="Student Name:", font=('Arial', 10, 'bold')).pack(side='left', padx=5)
        self.search_entry = tk.Entry(search_input_frame, width=25, font=('Arial', 10))
        self.search_entry.pack(side='left', padx=5)
        self.search_entry.bind('<Return>', lambda e: self.search_certificates())
        
        search_button = tk.Button(
            search_input_frame,
            text="🔍 Search",
            command=self.search_certificates,
            bg='#3498db',
            fg='white',
            font=('Arial', 10, 'bold')
        )
        search_button.pack(side='left', padx=5)
        
        # Results area
        results_label = tk.Label(search_frame, text="Search Results:", font=('Arial', 12, 'bold'))
        results_label.pack(anchor='w', padx=10, pady=(20, 5))
        
        self.search_results = scrolledtext.ScrolledText(
            search_frame,
            height=20,
            width=80,
            font=('Courier', 9)
        )
        self.search_results.pack(expand=True, fill='both', padx=10, pady=5)
    
    def create_view_all_tab(self):
        """Create the View All Certificates tab."""
        view_frame = ttk.Frame(self.notebook)
        self.notebook.add(view_frame, text="📊 View All")
        
        # Title and refresh button frame
        title_frame = tk.Frame(view_frame)
        title_frame.pack(fill='x', pady=10)
        
        title_label = tk.Label(title_frame, text="All Certificates", font=('Arial', 14, 'bold'))
        title_label.pack(side='left', padx=10)
        
        refresh_button = tk.Button(
            title_frame,
            text="🔄 Refresh",
            command=self.refresh_all_certificates,
            bg='#9b59b6',
            fg='white',
            font=('Arial', 10)
        )
        refresh_button.pack(side='right', padx=10)
        
        # Export button
        export_button = tk.Button(
            title_frame,
            text="💾 Export to JSON",
            command=self.export_blockchain,
            bg='#f39c12',
            fg='white',
            font=('Arial', 10)
        )
        export_button.pack(side='right', padx=5)
        
        # Certificates display
        self.all_certificates_display = scrolledtext.ScrolledText(
            view_frame,
            height=25,
            width=85,
            font=('Courier', 9)
        )
        self.all_certificates_display.pack(expand=True, fill='both', padx=10, pady=5)
        
        # Initial load
        self.refresh_all_certificates()
    
    def create_blockchain_info_tab(self):
        """Create the Blockchain Information tab."""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="ℹ️ Blockchain Info")
        
        # Title
        title_label = tk.Label(info_frame, text="Blockchain Information", font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Info display frame
        info_display_frame = tk.Frame(info_frame, bg='white', relief='raised', bd=2)
        info_display_frame.pack(fill='x', padx=20, pady=10)
        
        self.info_labels = {}
        
        info_items = [
            ("Total Blocks:", "total_blocks"),
            ("Total Certificates:", "total_certificates"),
            ("Chain Validity:", "is_valid"),
            ("Latest Block Hash:", "latest_block_hash")
        ]
        
        for i, (label_text, key) in enumerate(info_items):
            tk.Label(info_display_frame, text=label_text, font=('Arial', 11, 'bold')).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            self.info_labels[key] = tk.Label(info_display_frame, text="", font=('Arial', 11))
            self.info_labels[key].grid(row=i, column=1, sticky='w', padx=10, pady=5)
        
        # Refresh button
        refresh_info_button = tk.Button(
            info_frame,
            text="🔄 Refresh Information",
            command=self.update_info_display,
            bg='#2ecc71',
            fg='white',
            font=('Arial', 12, 'bold'),
            pady=5
        )
        refresh_info_button.pack(pady=20)
        
        # Full blockchain display
        blockchain_label = tk.Label(info_frame, text="Full Blockchain Display:", font=('Arial', 12, 'bold'))
        blockchain_label.pack(anchor='w', padx=10, pady=(20, 5))
        
        self.blockchain_display = scrolledtext.ScrolledText(
            info_frame,
            height=15,
            width=85,
            font=('Courier', 8)
        )
        self.blockchain_display.pack(expand=True, fill='both', padx=10, pady=5)
        
        # Show blockchain button
        show_blockchain_button = tk.Button(
            info_frame,
            text="🔗 Show Full Blockchain",
            command=self.show_full_blockchain,
            bg='#34495e',
            fg='white',
            font=('Arial', 10)
        )
        show_blockchain_button.pack(pady=5)
    
    def create_verification_tab(self):
        """Create the Verification tab."""
        verify_frame = ttk.Frame(self.notebook)
        self.notebook.add(verify_frame, text="🔒 Verification")
        
        # Title
        title_label = tk.Label(verify_frame, text="Blockchain Verification", font=('Arial', 14, 'bold'))
        title_label.pack(pady=20)
        
        # Verification button
        verify_button = tk.Button(
            verify_frame,
            text="🔒 Verify Blockchain Integrity",
            command=self.verify_blockchain,
            bg='#e67e22',
            fg='white',
            font=('Arial', 14, 'bold'),
            pady=10
        )
        verify_button.pack(pady=20)
        
        # Results frame
        self.verify_results_frame = tk.Frame(verify_frame, bg='white', relief='raised', bd=2)
        self.verify_results_frame.pack(fill='x', padx=50, pady=20)
        
        self.verify_status_label = tk.Label(
            self.verify_results_frame,
            text="Click 'Verify Blockchain Integrity' to check the blockchain",
            font=('Arial', 12),
            pady=20
        )
        self.verify_status_label.pack()
        
        # Verification details
        details_label = tk.Label(verify_frame, text="Verification Details:", font=('Arial', 12, 'bold'))
        details_label.pack(anchor='w', padx=10, pady=(20, 5))
        
        self.verify_details = scrolledtext.ScrolledText(
            verify_frame,
            height=15,
            width=80,
            font=('Courier', 9)
        )
        self.verify_details.pack(expand=True, fill='both', padx=10, pady=5)
    
    def add_certificate(self):
        """Add a new certificate to the blockchain."""
        try:
            # Get values from entries
            student_name = self.student_name_entry.get().strip()
            course_name = self.course_name_entry.get().strip()
            grade = self.grade_entry.get().strip()
            issued_by = self.issued_by_entry.get().strip()
            year_str = self.year_entry.get().strip()
            
            # Validate inputs
            if not all([student_name, course_name, grade, issued_by, year_str]):
                messagebox.showerror("Error", "Please fill in all fields!")
                return
            
            try:
                year_of_issue = int(year_str)
                if year_of_issue < 1900 or year_of_issue > 2030:
                    messagebox.showerror("Error", "Please enter a valid year between 1900 and 2030!")
                    return
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid year!")
                return
            
            # Add to blockchain
            success = self.blockchain.add_certificate(
                student_name, course_name, grade, issued_by, year_of_issue
            )
            
            if success:
                latest_block = self.blockchain.get_latest_block()
                self.add_status_label.config(
                    text=f"✅ Certificate added successfully! Block hash: {latest_block.hash[:16]}...",
                    fg='green'
                )
                self.clear_form()
                self.update_info_display()
                messagebox.showinfo("Success", "Certificate added successfully to the blockchain!")
            else:
                self.add_status_label.config(text="❌ Failed to add certificate!", fg='red')
                messagebox.showerror("Error", "Failed to add certificate!")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def clear_form(self):
        """Clear all input fields."""
        self.student_name_entry.delete(0, tk.END)
        self.course_name_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)
        self.issued_by_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.add_status_label.config(text="")
    
    def search_certificates(self):
        """Search for certificates by student name."""
        search_term = self.search_entry.get().strip()
        
        if not search_term:
            messagebox.showerror("Error", "Please enter a student name to search!")
            return
        
        certificates = self.blockchain.search_certificates_by_student(search_term)
        
        # Clear previous results
        self.search_results.delete(1.0, tk.END)
        
        if certificates:
            self.search_results.insert(tk.END, f"🔍 Found {len(certificates)} certificate(s) for '{search_term}':\n")
            self.search_results.insert(tk.END, "=" * 70 + "\n\n")
            
            for i, cert in enumerate(certificates, 1):
                self.search_results.insert(tk.END, f"📜 Certificate #{i}:\n")
                self.search_results.insert(tk.END, f"   👤 Student: {cert.student_name}\n")
                self.search_results.insert(tk.END, f"   📚 Course: {cert.course_name}\n")
                self.search_results.insert(tk.END, f"   🎓 Grade: {cert.grade}\n")
                self.search_results.insert(tk.END, f"   🏫 Issued by: {cert.issued_by}\n")
                self.search_results.insert(tk.END, f"   📅 Year: {cert.year_of_issue}\n")
                self.search_results.insert(tk.END, f"   🕐 Timestamp: {cert.timestamp}\n")
                self.search_results.insert(tk.END, f"   🔗 Block Hash: {cert.hash}\n")
                self.search_results.insert(tk.END, "\n" + "-" * 70 + "\n\n")
        else:
            self.search_results.insert(tk.END, f"❌ No certificates found for student '{search_term}'\n")
            self.search_results.insert(tk.END, "\nTip: Make sure you entered the correct student name (case-insensitive)")
    
    def refresh_all_certificates(self):
        """Refresh the display of all certificates."""
        certificates = self.blockchain.get_all_certificates()
        
        # Clear previous content
        self.all_certificates_display.delete(1.0, tk.END)
        
        if certificates:
            self.all_certificates_display.insert(tk.END, f"📊 Total Certificates: {len(certificates)}\n")
            self.all_certificates_display.insert(tk.END, "=" * 80 + "\n\n")
            
            for i, cert in enumerate(certificates, 1):
                self.all_certificates_display.insert(tk.END, f"📜 Certificate #{i}:\n")
                self.all_certificates_display.insert(tk.END, f"   👤 Student: {cert.student_name}\n")
                self.all_certificates_display.insert(tk.END, f"   📚 Course: {cert.course_name}\n")
                self.all_certificates_display.insert(tk.END, f"   🎓 Grade: {cert.grade}\n")
                self.all_certificates_display.insert(tk.END, f"   🏫 Issued by: {cert.issued_by}\n")
                self.all_certificates_display.insert(tk.END, f"   📅 Year: {cert.year_of_issue}\n")
                self.all_certificates_display.insert(tk.END, f"   🕐 Timestamp: {cert.timestamp}\n")
                self.all_certificates_display.insert(tk.END, f"   🔗 Block Hash: {cert.hash[:32]}...\n")
                self.all_certificates_display.insert(tk.END, "\n" + "-" * 80 + "\n\n")
        else:
            self.all_certificates_display.insert(tk.END, "❌ No certificates found in the blockchain.")
    
    def update_info_display(self):
        """Update the blockchain information display."""
        info = self.blockchain.get_chain_info()
        
        self.info_labels['total_blocks'].config(text=str(info['total_blocks']))
        self.info_labels['total_certificates'].config(text=str(info['total_certificates']))
        
        if info['is_valid']:
            self.info_labels['is_valid'].config(text="✅ Valid", fg='green')
        else:
            self.info_labels['is_valid'].config(text="❌ Invalid", fg='red')
        
        self.info_labels['latest_block_hash'].config(text=info['latest_block_hash'][:32] + "...")
    
    def show_full_blockchain(self):
        """Display the full blockchain."""
        self.blockchain_display.delete(1.0, tk.END)
        
        result = confirm = messagebox.askyesno(
            "Confirmation", 
            "This will display all blocks in the blockchain. Continue?"
        )
        
        if result:
            blockchain_str = str(self.blockchain)
            self.blockchain_display.insert(tk.END, blockchain_str)
        else:
            self.blockchain_display.insert(tk.END, "Operation cancelled by user.")
    
    def verify_blockchain(self):
        """Verify the blockchain integrity."""
        is_valid = self.blockchain.is_chain_valid()
        
        # Update status
        if is_valid:
            self.verify_status_label.config(
                text="✅ Blockchain Integrity Verified! The chain is valid.",
                fg='green',
                font=('Arial', 12, 'bold')
            )
        else:
            self.verify_status_label.config(
                text="❌ Blockchain Integrity Compromised! The chain has been tampered with.",
                fg='red',
                font=('Arial', 12, 'bold')
            )
        
        # Update details
        self.verify_details.delete(1.0, tk.END)
        
        self.verify_details.insert(tk.END, "🔒 BLOCKCHAIN VERIFICATION REPORT\n")
        self.verify_details.insert(tk.END, "=" * 50 + "\n\n")
        
        self.verify_details.insert(tk.END, f"🕐 Verification Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.verify_details.insert(tk.END, f"📊 Total Blocks: {len(self.blockchain.chain)}\n")
        self.verify_details.insert(tk.END, f"📜 Total Certificates: {len(self.blockchain.chain) - 1}\n")
        self.verify_details.insert(tk.END, f"🔒 Chain Status: {'✅ VALID' if is_valid else '❌ INVALID'}\n\n")
        
        # Detailed verification
        self.verify_details.insert(tk.END, "📋 BLOCK-BY-BLOCK VERIFICATION:\n")
        self.verify_details.insert(tk.END, "-" * 40 + "\n")
        
        for i in range(len(self.blockchain.chain)):
            block = self.blockchain.chain[i]
            
            # Check hash validity
            calculated_hash = block.calculate_hash()
            hash_valid = calculated_hash == block.hash
            
            # Check previous hash link (skip genesis block)
            link_valid = True
            if i > 0:
                previous_block = self.blockchain.chain[i - 1]
                link_valid = block.previous_hash == previous_block.hash
            
            status = "✅ OK" if hash_valid and link_valid else "❌ ERROR"
            
            self.verify_details.insert(tk.END, f"\nBlock #{i}: {status}\n")
            self.verify_details.insert(tk.END, f"  Hash Valid: {'✅' if hash_valid else '❌'}\n")
            if i > 0:
                self.verify_details.insert(tk.END, f"  Link Valid: {'✅' if link_valid else '❌'}\n")
            self.verify_details.insert(tk.END, f"  Hash: {block.hash[:32]}...\n")
    
    def export_blockchain(self):
        """Export the blockchain to a JSON file."""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                title="Save Blockchain Export"
            )
            
            if filename:
                success = self.blockchain.export_to_json(filename)
                
                if success:
                    messagebox.showinfo("Success", f"Blockchain exported successfully to '{filename}'!")
                else:
                    messagebox.showerror("Error", f"Failed to export blockchain to '{filename}'!")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during export: {str(e)}")


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = BlockchainGUI(root)
    
    # Center the window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()
