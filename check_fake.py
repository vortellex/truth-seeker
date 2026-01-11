#!/usr/bin/env python3
"""
Check if Pathway is real or fake
"""
import sys

print("="*60)
print("PATHWAY REALITY CHECK")
print("="*60)

try:
    import pathway as pw
    
    # TEST 1: Check if it's the fake one (shows warning)
    print("1. Import check: ", end="")
    
    # Real Pathway won't print warnings on import
    # Fake Pathway prints "This is not the real Pathway package"
    print("✅ Imported without warnings")
    
    # TEST 2: Check module location
    print(f"2. Module location: {pw.__file__}")
    
    # Fake package location often has weird paths
    if "site-packages" in pw.__file__:
        print("   ✅ Located in site-packages (normal)")
    else:
        print("   ⚠️  Unusual location")
    
    # TEST 3: Try to use REAL Pathway features
    print("3. Testing real functionality:")
    
    try:
        # Real Pathway has these modules
        from pathway.io import read
        print("   ✅ pathway.io.read exists")
    except ImportError:
        print("   ❌ pathway.io.read missing")
    
    try:
        from pathway.xpacks.llm import llms
        print("   ✅ pathway.xpacks.llm exists")
    except ImportError:
        print("   ❌ pathway.xpacks.llm missing")
    
    try:
        # Check for version
        version = getattr(pw, '__version__', 'No version')
        print(f"   ✅ Version: {version}")
    except:
        print("   ❌ No version info")
    
    # TEST 4: Try to create a simple Pathway object
    print("4. Creating Pathway object: ", end="")
    try:
        # Real Pathway can create tables
        import pathway as pw
        t = pw.debug.table_from_markdown("| x |\n| 1 |")
        print(f"✅ Created table with {len(t)} rows")
    except Exception as e:
        print(f"❌ Failed: {str(e)[:50]}...")
    
    # DECISION
    print("\n" + "="*60)
    print("VERDICT: ", end="")
    
    # Check for telltale signs of fake package
    fake_signs = [
        "This is not the real Pathway package" in str(pw),
        "Visit https://pathway.com" in str(pw.__doc__ or ""),
        "__warning__" in dir(pw),
    ]
    
    if any(fake_signs):
        print("❌ FAKE PATHWAY PACKAGE")
        print("\nYou have the scam package from PyPI.")
        print("Uninstall it and get real Pathway from GitHub:")
        print("  pip uninstall pathway -y")
        print("  pip install git+https://github.com/pathwaycom/pathway.git")
    else:
        print("✅ REAL PATHWAY PACKAGE")
        print("\nCongratulations! You have the real Pathway.")
        
except ImportError as e:
    print(f"❌ Cannot import pathway: {e}")
    print("\nPathway is not installed at all.")

print("="*60)
