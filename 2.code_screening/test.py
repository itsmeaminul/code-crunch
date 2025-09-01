# import torch
# import torch.nn as nn

# class WeightedMSELoss(nn.Module):
#     def __init__(self, weight=None):
#         super(WeightedMSELoss, self).__init__()
#         self.weight = weight

#     def forward(self, predictions, targets):
#         if self.weight is not None:
#             return torch.mean(self.weight * (predictions - targets) ** 2)
#         else:
#             return torch.mean((predictions - targets) ** 2)

# loss_fn = WeightedMSELoss(weight=torch.tensor([1.0, 2.0, 1.0]))
# predictions = torch.tensor([0.8, 0.4, 0.6])
# targets = torch.tensor([1.0, 0.0, 0.5])
# loss = loss_fn(predictions, targets)
# print(loss)

def modify_dict(data, action, key=None, value=None):
    if action == 'insert':
        if key in data:
            return f"Key '{key}' already exists. Use 'update' instead."
        data[key] = value
        return f"Inserted: {key} → {value}"

    elif action == 'update':
        if key not in data:
            return f"Key '{key}' not found. Use 'insert' to add it."
        data[key] = value
        return f"Updated: {key} → {value}"

    elif action == 'delete':
        if key in data:
            del data[key]
            return f"Deleted: {key}"
        else:
            return f"Key '{key}' not found."

    else:
        return "Invalid action. Use 'insert', 'update', or 'delete'."


store = {'name': 'Aminul', 'age': 30}

print(modify_dict(store, 'insert', 'city', 'Dhaka'))
# ➜ Inserted: city → Dhaka

print(modify_dict(store, 'update', 'age', 31))
# ➜ Updated: age → 31

print(modify_dict(store, 'delete', 'name'))
# ➜ Deleted: name

print(store)
# ➜ {'age': 31, 'city': 'Dhaka'}

