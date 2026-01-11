#!/usr/bin/env python3
print("="*50)
print("FINAL INSTALLATION TEST")
print("="*50)

tests = [
    ("Pathway", "import pathway as pw"),
    ("LiteLLM", "import litellm"),
    ("Sentence-Transformers", "from sentence_transformers import SentenceTransformer"),
]

all_passed = True
for name, import_cmd in tests:
    try:
        exec(import_cmd)
        print(f"✅ {name}")
    except ImportError as e:
        print(f"❌ {name}: {e}")
        all_passed = False

print("\n" + "="*50)
if all_passed:
    print("🎉 ALL PACKAGES INSTALLED SUCCESSFULLY!")
    print("Ready to build your hackathon project.")
else:
    print("⚠️ Some packages missing.")
    print("Run: pip install 'litellm>=1.35' sentence-transformers")
print("="*50)
