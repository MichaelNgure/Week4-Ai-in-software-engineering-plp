# Manual Implementation of a function to sort a list of dictionaries by a specific key

def sort_by_key(data,key):
    '''Sorts a list of dictionaries by a specified key.'''
    return sorted(data, key=lambda x: x[key])

# Example usage
people = [
    {'name': 'Alice', 'age': 30},   
    {'name': 'Bob', 'age': 25},
    {'name': 'Charlie', 'age': 35}
]

sorted_people = sort_by_key(people, 'age')
print(sorted_people)

# Ai Suggested(Github Copilot or Tabnine)

def sort_by_key(data, key):
    return sorted(data, key=lambda item: item.get(key,0))

#2. Both implementations achieve the same goal: sorting dictionaries by a key. However, the AI-suggested version is more robust because it uses item.get(key, 0) — meaning if a dictionary is missing the key, it won’t crash but will assign a default value (0). This shows how AI tools like GitHub Copilot leverage context-based learning to suggest safer, more generalizable code.


#3. Overall, AI-powered code completion accelerates development by reducing debugging effort and encouraging best practices. It demonstrates an understanding of potential data irregularities that a human might overlook, improving overall code resilience.
