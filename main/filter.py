# main/filter_script.py

def parse_array(input_string):
    """Convert comma-separated string to list"""
    if not input_string:
        return []
    
    # Split by comma and strip whitespace
    items = [item.strip() for item in input_string.split(',')]
    
    # Try to convert to numbers if possible
    converted_items = []
    for item in items:
        try:
            # Try integer
            converted_items.append(int(item))
        except ValueError:
            try:
                # Try float
                converted_items.append(float(item))
            except ValueError:
                # Keep as string
                converted_items.append(item)
    
    return converted_items

def filter_array(arr, filter_type, filter_value=None):
    """
    Filter array based on criteria
    
    Parameters:
    - arr: list to filter
    - filter_type: string ('greater_than', 'less_than', 'equal_to', 'contains', 'remove_duplicates', 'sort')
    - filter_value: value to compare against (for numeric/text filters)
    
    Returns:
    - filtered list
    - description of filter applied
    """
    
    if not arr:
        return [], "Empty array"
    
    original_count = len(arr)
    
    # Handle different filter types
    if filter_type == 'greater_than':
        try:
            # Try numeric comparison
            filter_value = float(filter_value)
            filtered = [x for x in arr if isinstance(x, (int, float)) and x > filter_value]
            desc = f"Values greater than {filter_value}"
        except (ValueError, TypeError):
            filtered = []
            desc = f"Invalid filter value: {filter_value}"
    
    elif filter_type == 'less_than':
        try:
            filter_value = float(filter_value)
            filtered = [x for x in arr if isinstance(x, (int, float)) and x < filter_value]
            desc = f"Values less than {filter_value}"
        except (ValueError, TypeError):
            filtered = []
            desc = f"Invalid filter value: {filter_value}"
    
    elif filter_type == 'equal_to':
        try:
            # Try numeric comparison
            filter_value = float(filter_value)
            filtered = [x for x in arr if x == filter_value]
        except (ValueError, TypeError):
            # String comparison
            filtered = [x for x in arr if str(x) == str(filter_value)]
        desc = f"Values equal to {filter_value}"
    
    elif filter_type == 'contains':
        filter_value = str(filter_value).lower()
        filtered = [x for x in arr if filter_value in str(x).lower()]
        desc = f"Values containing '{filter_value}'"
    
    elif filter_type == 'remove_duplicates':
        # Preserve order while removing duplicates
        filtered = []
        for item in arr:
            if item not in filtered:
                filtered.append(item)
        desc = f"Removed {original_count - len(filtered)} duplicate items"
    
    elif filter_type == 'sort':
        try:
            # Try numeric sort
            filtered = sorted(arr)
            desc = "Array sorted in ascending order"
        except TypeError:
            # Sort as strings if mixed types
            filtered = sorted(arr, key=str)
            desc = "Array sorted as strings"
    
    else:
        filtered = arr
        desc = "No filter applied"
    
    return filtered, desc

def advanced_filter(arr, min_value=None, max_value=None, contains=None, 
                   remove_duplicates=False, sort=False, reverse=False):
    """
    Advanced filtering with multiple conditions
    
    Parameters:
    - arr: list to filter
    - min_value: minimum value threshold
    - max_value: maximum value threshold
    - contains: text to search for
    - remove_duplicates: boolean to remove duplicates
    - sort: boolean to sort
    - reverse: boolean for reverse sort
    """
    
    filtered = arr.copy()
    
    # Apply numeric filters
    if min_value is not None:
        filtered = [x for x in filtered if isinstance(x, (int, float)) and x >= min_value]
    
    if max_value is not None:
        filtered = [x for x in filtered if isinstance(x, (int, float)) and x <= max_value]
    
    # Apply text filter
    if contains:
        contains = str(contains).lower()
        filtered = [x for x in filtered if contains in str(x).lower()]
    
    # Remove duplicates
    if remove_duplicates:
        unique = []
        for item in filtered:
            if item not in unique:
                unique.append(item)
        filtered = unique
    
    # Sort
    if sort:
        try:
            filtered = sorted(filtered, reverse=reverse)
        except TypeError:
            filtered = sorted(filtered, key=str, reverse=reverse)
    
    return filtered