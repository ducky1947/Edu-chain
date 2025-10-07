# Educational Certificate Blockchain System 🎓

A secure blockchain implementation for storing and verifying student academic certificates using Python.

## 🌟 Features

- **Secure Blockchain Architecture**: Uses SHA-256 hashing for tamper-proof certificate storage
- **Certificate Management**: Add, search, and verify academic certificates
- **Integrity Verification**: Built-in blockchain validation to detect tampering
- **Dual Interface Options**: 
  - Console-based terminal interface
  - Modern graphical user interface (GUI)
- **Export Functionality**: Export blockchain data to JSON format
- **No External Dependencies**: Uses only Python standard library

## 📁 Project Structure

```
Edu-chain/
├── blockchain.py      # Core blockchain implementation
├── console_app.py     # Terminal-based interface
├── gui_app.py        # Graphical user interface
├── main.py           # Main launcher script
└── README.md         # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- No additional packages required (uses Python standard library only)

### Installation & Setup

1. **Clone or Download** the project files
2. **Navigate** to the project directory:
   ```bash
   cd Edu-chain
   ```
3. **Activate the virtual environment** (if created):
   ```bash
   # Windows
   .\blockchainvenv\Scripts\Activate.ps1
   
   # Linux/Mac
   source blockchainvenv/bin/activate
   ```

### Running the Application

#### Option 1: Use the Main Launcher (Recommended)
```bash
python main.py
```
This will show you a menu to choose between console and GUI interfaces.

#### Option 2: Direct Interface Launch

**Console Interface:**
```bash
python console_app.py
```

**GUI Interface:**
```bash
python gui_app.py
```

## 📚 Usage Guide

### Console Interface Features

1. **Add New Certificate**: Store student certificates in the blockchain
2. **Search Certificates**: Find certificates by student name
3. **View All Certificates**: Display all stored certificates
4. **Verify Blockchain**: Check blockchain integrity
5. **View Information**: Display blockchain statistics
6. **Export Data**: Save blockchain to JSON file
7. **Display Blockchain**: Show complete blockchain structure

### GUI Interface Features

The GUI provides the same functionality with an intuitive graphical interface:

- **📜 Add Certificate Tab**: Form-based certificate entry
- **🔍 Search Tab**: Interactive certificate search
- **📊 View All Tab**: Comprehensive certificate listing with export option
- **ℹ️ Blockchain Info Tab**: Real-time blockchain statistics and full chain display
- **🔒 Verification Tab**: Detailed blockchain integrity verification

## 🔧 Core Components

### Block Class
Each block contains:
- **Student Information**: Name, course, grade, issuing institution, year
- **Blockchain Data**: Timestamp, previous block hash, current block hash
- **Security**: SHA-256 hash calculation for integrity

### Blockchain Class
Main blockchain functionality:
- **Chain Management**: Add blocks, maintain chain integrity
- **Validation**: Verify entire blockchain for tampering
- **Search Operations**: Find certificates by student name
- **Data Export**: JSON export functionality

## 🛡️ Security Features

1. **Cryptographic Hashing**: Each block uses SHA-256 for secure hash generation
2. **Chain Linking**: Blocks are cryptographically linked via hash references
3. **Tamper Detection**: Any modification to historical data is immediately detectable
4. **Immutable Records**: Once added, certificates cannot be altered without detection

## 📊 Sample Data

The application includes sample certificates for demonstration:
- Alice Johnson - Computer Science (A+) - MIT University (2023)
- Bob Smith - Mathematics (A) - Harvard University (2023)
- Carol Davis - Physics (B+) - Stanford University (2022)
- David Wilson - Chemistry (A-) - UCLA (2022)

## 🔍 How Blockchain Verification Works

1. **Hash Validation**: Recalculates each block's hash and compares with stored hash
2. **Chain Validation**: Verifies each block correctly references the previous block's hash
3. **Integrity Report**: Provides detailed verification results for each block

## 📤 Export Functionality

- Export complete blockchain to JSON format
- Includes all certificate data and blockchain metadata
- Preserves hash values for external verification

## 🎯 Use Cases

- **Educational Institutions**: Secure certificate issuance and verification
- **Employers**: Verify candidate credentials authenticity
- **Students**: Maintain tamper-proof academic records
- **Regulatory Bodies**: Audit educational certifications

## 🔧 Customization

The system can be easily extended to include:
- Additional certificate fields
- Different validation rules
- Network distribution capabilities
- Database integration
- Advanced search filters

## ⚠️ Important Notes

- This is a simplified blockchain implementation for educational purposes
- In production, consider additional features like consensus mechanisms
- For real-world use, implement proper key management and access controls
- Consider scalability requirements for large-scale deployments

## 🤝 Contributing

Feel free to:
- Add new features
- Improve the user interface
- Enhance security measures
- Add test cases
- Optimize performance

## 📄 License

This project is open-source and available for educational and commercial use.

## 🆘 Troubleshooting

**Issue**: GUI doesn't start
- **Solution**: Ensure Python includes tkinter (usually bundled with Python)

**Issue**: Console characters not displaying properly
- **Solution**: Use a terminal that supports Unicode characters

**Issue**: Export fails
- **Solution**: Check file permissions in the target directory

## 📞 Support

For questions or issues:
1. Check the console output for error messages
2. Verify all files are in the same directory
3. Ensure Python version compatibility (3.7+)

---

**🎓 Educational Certificate Blockchain System - Securing Academic Credentials with Blockchain Technology**
Blockchain-Based Certificate Verification
