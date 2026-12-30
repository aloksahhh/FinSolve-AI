# MLP Model Training

## 1. Introduction

After developing the MLP classifier architecture, the next stage was training the model using the prepared financial question dataset.

The training process is implemented in:

`model/train.py`

The purpose of training is to allow the model to learn patterns in financial questions and classify them into the four supported financial categories.

## 2. Dataset Preparation

The training script imports and executes the `prepare_data()` function.

This function provides:

- Training questions and labels
- Validation questions and labels
- Testing questions and labels
- Vocabulary size

The training dataset contains 252 questions, while the validation and testing datasets contain 54 questions each.

## 3. Model Configuration

The MLP model is configured using the following parameters:

| Parameter | Value |
|---|---:|
| Embedding Dimension | 16 |
| Hidden Dimension | 32 |
| Number of Classes | 4 |
| Maximum Sequence Length | 30 |

The vocabulary size is obtained dynamically from the dataset preparation process.

## 4. Training Device

The training script checks whether Apple's Metal Performance Shaders (MPS) backend is available.

If MPS is available, the model uses the Apple GPU acceleration backend.

Otherwise, training runs on the CPU.

The device selection is implemented using:

`torch.backends.mps.is_available()`

## 5. Loss Function

The model uses PyTorch's `CrossEntropyLoss()` as its loss function.

Cross-entropy loss measures the difference between the model's predicted class scores and the actual category labels.

The training process attempts to minimize this loss by updating the model parameters.

## 6. Optimizer

The Adam optimizer is used to update the learnable parameters of the MLP classifier.

Configuration:

| Parameter | Value |
|---|---:|
| Optimizer | Adam |
| Learning Rate | 0.001 |

The optimizer adjusts model parameters using gradients calculated during backpropagation.

## 7. Batch Configuration

The training dataset is converted into batches using PyTorch's `TensorDataset` and `DataLoader`.

Configuration:

| Parameter | Value |
|---|---:|
| Batch Size | 8 |
| Shuffle | True |

The model processes eight training questions per batch, except for the final batch, which may contain fewer questions.

Shuffling changes the order of training examples between epochs.

## 8. Training Process

The model is trained for a maximum of 30 epochs.

Each epoch follows these steps:

1. Set the model to training mode using `model.train()`.
2. Load a batch of questions and their labels.
3. Move the batch to the selected training device.
4. Clear previous gradients using `optimizer.zero_grad()`.
5. Perform forward propagation.
6. Calculate the training loss using CrossEntropyLoss.
7. Perform backpropagation using `loss.backward()`.
8. Update model parameters using `optimizer.step()`.
9. Calculate and display the average training loss for the epoch.

The training loss is calculated from the losses of the individual training batches.

## 9. Validation Process

After each training epoch, the model is evaluated using the validation dataset.

The script switches the model to evaluation mode using:

`model.eval()`

Gradient tracking is disabled using:

`torch.no_grad()`

The validation process calculates:

- Validation Loss
- Validation Accuracy

Validation accuracy is calculated by comparing predicted categories with their actual labels.

The validation metrics are displayed after every epoch to monitor the model's performance during training.

## 10. Validation Predictions

After the training loop finishes, the script generates predictions for the validation dataset.

The predicted numerical labels are converted into their corresponding financial category names.

The actual and predicted categories are displayed for each validation question.

This helps inspect how the trained model classifies individual questions.

## 11. Model Checkpoint Saving

After training, the model configuration and learned parameters are saved using PyTorch's `torch.save()` function.

Checkpoint location:

`model/financial_classifier.pth`

The saved checkpoint contains:

| Checkpoint Field | Description |
|---|---|
| model_state_dict | Learned model parameters |
| vocab_size | Vocabulary size |
| embedding_dim | Embedding dimension |
| hidden_dim | Hidden layer dimension |
| num_classes | Number of output categories |
| max_length | Maximum input sequence length |

This checkpoint can be loaded later to reconstruct the trained classifier.

## 12. Training Configuration Summary

| Training Parameter | Configuration |
|---|---|
| Model | MLP Classifier |
| Dataset | Financial Questions Dataset |
| Training Samples | 252 |
| Validation Samples | 54 |
| Testing Samples | 54 |
| Embedding Dimension | 16 |
| Hidden Dimension | 32 |
| Loss Function | CrossEntropyLoss |
| Optimizer | Adam |
| Learning Rate | 0.001 |
| Batch Size | 8 |
| Number of Epochs | 30 |
| Training Device | Apple MPS when available, otherwise CPU |
| Checkpoint | `model/financial_classifier.pth` |

## 13. Training Implementation Notes

The current implementation trains for all 30 epochs without early stopping.

The checkpoint is saved after the final training epoch. The script does not select and save the checkpoint with the best validation loss.

Although the testing tensors are prepared, they are not used during this training process. Testing is performed separately.

## 14. Conclusion

The MLP training implementation establishes the complete training workflow for the first classifier in FinSolve AI.

It uses Adam optimization, cross-entropy loss, mini-batch training, backpropagation, and validation monitoring.

The trained model is saved as a checkpoint so that it can be loaded for subsequent evaluation and integration into the financial problem-solving application.