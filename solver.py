import pandas as pd

def get_graph_and_classes(data):
    """
    Input: DataFrame with 'Class', 'Teacher', 'Room'
    Output:
    1. classes_list: ['Class A', 'Class B', ...]
    2. adj_list: {'Class A': {'Class C'}, 'Class B': {'Class D'}, ...}
    """
    classes_list = list(data['Class'])
    n = len(classes_list)
    
    adj_list = {subject: set() for subject in classes_list}

    
    for i in range(n):
        for j in range(i + 1, n):
            class1 = data.iloc[i]
            class2 = data.iloc[j]
            
            # --- CLASH LOGIC ---
           
            
            # 1. Teacher Clash
            if class1['Teacher'] == class2['Teacher']:
                adj_list[class1['Class']].add(class2['Class'])
                adj_list[class2['Class']].add(class1['Class'])
            
            # 2. Room Clash
            elif class1['Room'] == class2['Room']:
                adj_list[class1['Class']].add(class2['Class'])
                adj_list[class2['Class']].add(class1['Class'])
            
    
    final_adj_list = {key: list(value) for key, value in adj_list.items()}
                
    return classes_list, final_adj_list

def greedy_coloring(classes_list, adj_list):
    """
    Input: List of classes and their adjacency list
    Output: Dictionary of {class: timeslot_number}
    """
    
    result_colors = {subject: 0 for subject in classes_list}
    
    
    for subject_node in classes_list:
        
        
        used_colors = set()
        for neighbor in adj_list[subject_node]:
            if result_colors[neighbor] != 0:
                used_colors.add(result_colors[neighbor])
        
     
        new_color = 1
        while True:
            if new_color not in used_colors:
                
                break
            new_color += 1
            
       
        result_colors[subject_node] = new_color
        
    return result_colors