#!/usr/bin/env python3
"""
Quick test to verify gender filter is working.
"""

from config.config import TARGET_LOCATIONS, EXCLUSION_KEYWORDS

def test_gender_filter():
    """Test that gender filter catches female-only posts."""
    
    print("🧪 Testing Gender Filter\n")
    print("=" * 60)
    
    # Test posts
    test_cases = [
        ("Looking for 2BHK in Indranagar", False),  # Should pass
        ("Flat available in Domlur, female only", True),  # Should be filtered
        ("Roommate needed in Murugeshpalya for girls", True),  # Should be filtered
        ("PG accommodation in Indranagar, ladies only", True),  # Should be filtered
        ("2BHK in Domlur for rent", False),  # Should pass
        ("Girls only PG near Indranagar metro", True),  # Should be filtered
        ("Shared room in Domlur", False),  # Should pass
    ]
    
    def contains_exclusion(text):
        """Check if text contains exclusion keywords."""
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in EXCLUSION_KEYWORDS)
    
    print("\nTest Results:")
    print("-" * 60)
    
    passed = 0
    failed = 0
    
    for text, should_be_filtered in test_cases:
        is_filtered = contains_exclusion(text)
        status = "✅ PASS" if is_filtered == should_be_filtered else "❌ FAIL"
        
        if is_filtered == should_be_filtered:
            passed += 1
        else:
            failed += 1
        
        action = "FILTERED" if is_filtered else "ALLOWED"
        print(f"{status}: {action:10} | {text}")
    
    print("-" * 60)
    print(f"\nResults: {passed} passed, {failed} failed\n")
    
    if failed == 0:
        print("✅ All tests passed! Gender filter is working correctly.\n")
    else:
        print("⚠️  Some tests failed. Check the filter configuration.\n")
    
    print("=" * 60)
    print("\nConfigured Locations:")
    for loc in set([l.title() for l in TARGET_LOCATIONS if 'indra' in l or 'domlur' in l or 'murugesh' in l]):
        print(f"  • {loc}")
    
    print("\nExclusion Keywords:")
    for keyword in EXCLUSION_KEYWORDS:
        print(f"  • '{keyword}'")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_gender_filter()
