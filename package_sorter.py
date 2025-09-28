def sort(width, height, length, mass):
    """
    Sort packages into stacks based on volume and mass criteria.
    
    Args:
        width (float): Width in centimeters
        height (float): Height in centimeters  
        length (float): Length in centimeters
        mass (float): Mass in kilograms
    
    Returns:
        str: Stack name - 'STANDARD', 'SPECIAL', or 'REJECTED'
    """
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Apply sorting logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def run_tests():
    """Test the sort function with various package scenarios."""
    print("Testing Package Sorting Function")
    print("=" * 40)
    
    # Test cases: (width, height, length, mass, expected_result)
    test_cases = [
        # Standard packages
        (10, 10, 10, 5, "STANDARD"),           # Small and light
        (50, 50, 50, 10, "STANDARD"),          # Medium and light
        (100, 100, 99, 19, "STANDARD"),        # Just under limits
        
        # Bulky packages (volume >= 1,000,000)
        (100, 100, 100, 15, "SPECIAL"),        # Bulky by volume, not heavy
        (200, 100, 50, 10, "SPECIAL"),         # Bulky by volume, not heavy
        
        # Bulky packages (dimension >= 150)
        (150, 50, 50, 15, "SPECIAL"),          # Bulky by width, not heavy
        (50, 150, 50, 15, "SPECIAL"),          # Bulky by height, not heavy
        (50, 50, 150, 15, "SPECIAL"),          # Bulky by length, not heavy
        
        # Heavy packages
        (50, 50, 50, 20, "SPECIAL"),           # Heavy, not bulky
        (100, 80, 80, 25, "SPECIAL"),          # Heavy, not bulky
        
        # Rejected packages (both bulky and heavy)
        (150, 100, 100, 25, "REJECTED"),       # Bulky by dimension and heavy
        (100, 100, 100, 20, "REJECTED"),       # Bulky by volume and heavy
        (200, 200, 200, 50, "REJECTED"),       # Very bulky and very heavy
    ]
    
    passed = 0
    total = len(test_cases)
    
    for i, (w, h, l, m, expected) in enumerate(test_cases, 1):
        result = sort(w, h, l, m)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        
        volume = w * h * l
        is_bulky = volume >= 1_000_000 or w >= 150 or h >= 150 or l >= 150
        is_heavy = m >= 20
        
        print(f"Test {i:2d}: {w}×{h}×{l} cm, {m} kg")
        print(f"         Volume: {volume:,} cm³, Bulky: {is_bulky}, Heavy: {is_heavy}")
        print(f"         Expected: {expected}, Got: {result} {status}")
        print()
        
        if result == expected:
            passed += 1
    
    print(f"Results: {passed}/{total} tests passed")
    if passed == total:
        print("🎉 All tests passed! The sorting function works correctly.")
    else:
        print("⚠️  Some tests failed. Please check the implementation.")


if __name__ == "__main__":
    run_tests()
