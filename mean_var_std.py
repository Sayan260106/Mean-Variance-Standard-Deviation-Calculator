import numpy as np

def calculate(input_list):
    if len(input_list) == 0:
        raise ValueError("Input list must not be empty")
    
    if len(input_list) != 9:
        raise ValueError("Input list must contain exactly nine numbers.")

    data = np.array(input_list)
    
    data = data.reshape(3,3)

    calculations = {
        'mean': [np.mean(data, axis=0).tolist(), np.mean(data, axis=1).tolist(), np.mean(data).item()],
        'variance': [np.var(data, axis=0).tolist(), np.var(data, axis=1).tolist(), np.var(data).item()],
        'standard deviation': [np.std(data, axis=0).tolist(), np.std(data, axis=1).tolist(), np.std(data).item()],
        'max': [np.max(data, axis=0).tolist(), np.max(data, axis=1).tolist(), np.max(data).item()],
        'min': [np.min(data, axis=1).tolist(), np.min(data, axis=0).tolist(), np.min(data).item()],
        'sum': [np.sum(data, axis=0).tolist(), np.sum(data, axis=1).tolist(), np.sum(data).item()]
    }

    return calculations