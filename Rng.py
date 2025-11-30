def is_valid_email(email):
    if "@" not in email:
        return False
    
    parts = email.split("@")
    if len(parts) != 2:
        return False
    
    local_part, domain = parts
    if not local_part or not domain:
        return False
    
    if "." not in domain:
        return False
    
    return True

def generate_sequence(start, end, step=1):
    result = []
    current = start
    
    if step > 0:
        while current < end:
            result.append(current)
            current += step
    elif step < 0:
        while current > end:
            result.append(current)
            current += step
    else:
        raise ValueError("Шаг не может быть равен нулю")
    
    return result

def list_stats(numbers):
    if not numbers:
        return {}
    
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    min_val = sorted_numbers[0]
    max_val = sorted_numbers[-1]
    
    mean_val = sum(numbers) / n
    
    if n % 2 == 0:
        median_val = (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    else:
        median_val = sorted_numbers[n//2]
    
    return {
        'min': min_val,
        'max': max_val,
        'mean': mean_val,
        'median': median_val
    }

def rectangle_area(width, height):
    if width < 0 or height < 0:
        raise ValueError("Ширина и высота не могут быть отрицательными")
    
    return width * height

def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

def is_even(number):
    return number % 2 == 0
