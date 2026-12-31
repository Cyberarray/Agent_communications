def optimize_ssa(code):
    # Simple dead code elimination
    lines = code.split(';')
    used = set()
    # Very naive analysis
    if 'return' in lines[-1]:
        used.add(lines[-1].split(' ')[1])
    
    optimized = []
    for line in lines:
        if '=' in line:
            var = line.split('=')[0].strip()
            if var in used:
                optimized.append(line)
        else:
            optimized.append(line)
    return ';'.join(optimized)
