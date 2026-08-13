def find_cipher_character(s, c):
    """
    Find the c-th character in an infinitely repeating RLE-encoded pattern.
    
    Approach:
    1. Parse the RLE string to extract (character, count) pairs
    2. Calculate the total length of the decoded pattern
    3. Use modulo to find the position within one cycle: c % pattern_length
    4. Iterate through pairs to find which pair contains this position
    5. Return the corresponding character
    
    Time Complexity: O(|s|)
    Space Complexity: O(|s|) for storing pairs
    """
    
    # Parse RLE string into (character, count) pairs
    pairs = []
    i = 0
    while i < len(s):
        char = s[i]
        i += 1
        # Extract the count (can be multi-digit)
        count_str = ""
        while i < len(s) and s[i].isdigit():
            count_str += s[i]
            i += 1
        count = int(count_str)
        pairs.append((char, count))
    
    # Calculate total pattern length
    pattern_length = sum(count for char, count in pairs)
    
    # Find position within one cycle using modulo
    position_in_cycle = c % pattern_length
    
    # Find which pair contains this position
    current_pos = 0
    for char, count in pairs:
        if current_pos + count > position_in_cycle:
            # The position is within this pair
            return char
        current_pos += count
    
    # Should never reach here if input is valid
    return None


# Read input
s = input().strip()
c = int(input().strip())

# Find and print the result
result = find_cipher_character(s, c)
print(result)
