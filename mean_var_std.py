import numpy as np

def calculate(list):

    if len(list) < 9:

        raise ValueError("List must contain nine numbers.")

    else:

        new_array = np.array(list)

        new_array = new_array.reshape(3,3)

        mean_axis_1 = np.mean(new_array, axis=0).tolist()

        mean_axis_2 = np.mean(new_array, axis=1).tolist()

        mean_flattened  = np.mean(new_array).tolist()

        var_axis_1 = np.var(new_array, axis=0).tolist()

        var_axis_2 = np.var(new_array, axis=1).tolist()

        var_flattened  = np.var(new_array).tolist()

        std_axis_1 = np.std(new_array, axis=0).tolist()

        std_axis_2 = np.std(new_array, axis=1).tolist()

        std_flattened  = np.std(new_array).tolist()

        max_axis_1 = np.max(new_array, axis=0).tolist()

        max_axis_2 = np.max(new_array, axis=1).tolist()

        max_flattened  = np.max(new_array).tolist()

        min_axis_1 = np.min(new_array, axis=0).tolist()

        min_axis_2 = np.min(new_array, axis=1).tolist()

        min_flattened  = np.min(new_array).tolist()

        sum_axis_1 = np.sum(new_array, axis=0).tolist()

        sum_axis_2 = np.sum(new_array, axis=1).tolist()

        sum_flattened  = np.sum(new_array).tolist()


    calculations = {
  'mean': [mean_axis_1, mean_axis_2, mean_flattened],
  'variance': [var_axis_1, var_axis_2, var_flattened],
  'standard deviation': [std_axis_1, std_axis_2, std_flattened],
  'max': [max_axis_1, max_axis_2, max_flattened],
  'min': [min_axis_1, min_axis_2, min_flattened],
  'sum': [sum_axis_1, sum_axis_2, sum_flattened]
}


    return calculations