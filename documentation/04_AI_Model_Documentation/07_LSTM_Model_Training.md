# LSTM Model Training

## 1. Introduction

After implementing the LSTM classifier architecture, the next step was to train the model using the prepared financial question dataset.

The training process teaches the model to identify patterns in financial word problems and classify them into four categories:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

The training implementation uses PyTorch and includes validation, Adam optimization, and early stopping.

## 2. Dataset Preparation

The training script calls the `prepare_data()` function to load and prepare the dataset.

The dataset is divided into three subsets:

| Dataset | Number of Questions | Purpose |
|---|---:|---|
| Training | 252 | Learning model parameters |
| Validation | 54 | Monitoring model performance |
| Testing | 54 | Final model evaluation |
| **Total** | **360** | |

The training dataset is used to update the model parameters.

The validation dataset is used to monitor training performance and determine which checkpoint should be saved.

The testing dataset is reserved for the separate evaluation process.

## 3. Model Configuration

The LSTM model is initialized with the following configuration:

| Parameter | Value |
|---|---:|
| Embedding dimension | 16 |
| LSTM hidden dimension | 32 |
| Number of classes | 4 |
| Maximum sequence length | 30 |
| Maximum training epochs | 30 |
| Batch size | 8 |

The model uses the Apple MPS device when available. Otherwise, it uses the CPU.

## 4. Loss Function and Optimizer

### 4.1 Cross Entropy Loss

The training process uses `nn.CrossEntropyLoss()`.

```python
criterion = nn.CrossEntropyLoss()
```

This loss function measures the difference between the predicted category scores and the actual category labels.

The objective of training is to minimize this loss.

### 4.2 Adam Optimizer

The Adam optimizer is used to update the model parameters.

```python
optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)
```

The learning rate is set to 0.001.

Adam adjusts the model parameters using gradients calculated during backpropagation.

## 5. Batch Training

The training dataset is converted into a PyTorch `TensorDataset` and passed to a `DataLoader`.

```python
train_loader = DataLoader(
    train_dataset,
    batch_size=8,
    shuffle=True
)
```

The batch size is set to 8, meaning the model processes eight training examples at a time.

The `shuffle=True` parameter randomizes the training example order for each epoch.

## 6. Training Process

The training process runs for a maximum of 30 epochs.

During each epoch, the following operations are performed:

1. Set the model to training mode using `model.train()`.
2. Process training examples in batches.
3. Move input tensors and labels to the selected device.
4. Clear previous gradients using `optimizer.zero_grad()`.
5. Generate predictions through the model.
6. Calculate the training loss.
7. Perform backpropagation using `loss.backward()`.
8. Update model parameters using `optimizer.step()`.
9. Calculate the average training loss for the epoch.

The average training loss is calculated using the accumulated batch losses divided by the number of training batches.

## 7. Validation Process

After every training epoch, the model is evaluated using the validation dataset.

The model is switched to evaluation mode:

```python
model.eval()
```

Gradient calculations are disabled during validation:

```python
with torch.no_grad():
    outputs = model(X_val_device)
```

The validation process calculates:

- Validation loss
- Number of correctly classified questions
- Total validation questions
- Validation accuracy

Validation accuracy is calculated using:

\[
Accuracy = \frac{Correct\ Predictions}{Total\ Predictions} \times 100
\]

The validation loss is used to determine whether the current model is better than the previously saved checkpoint.

## 8. Early Stopping

Early stopping is implemented to prevent unnecessary training when validation loss stops improving.

Configuration:

```python
epochs = 30
patience = 5
```

Two variables are used to manage early stopping:

- `best_val_loss`: Stores the lowest validation loss achieved.
- `epochs_without_improvement`: Counts consecutive epochs without improvement.

### Early Stopping Logic

**When validation loss improves:**

1. Update `best_val_loss`.
2. Store the current epoch as `best_epoch`.
3. Reset `epochs_without_improvement` to zero.
4. Save the current model checkpoint.

**When validation loss does not improve:**

1. Increase `epochs_without_improvement` by one.
2. Continue training if the patience limit has not been reached.

If validation loss fails to improve for five consecutive epochs, training stops.

This approach also ensures that the best validation checkpoint is retained rather than automatically using the final epoch.

## 9. Model Checkpoint Saving

The trained model is saved at:

`model/financial_lstm_classifier.pth`

The checkpoint contains:

| Checkpoint Field | Purpose |
|---|---|
| `model_state_dict` | Stores the learned model parameters |
| `vocab_size` | Stores vocabulary size |
| `embedding_dim` | Stores embedding dimension |
| `hidden_dim` | Stores LSTM hidden dimension |
| `num_classes` | Stores number of output categories |
| `max_length` | Stores maximum input sequence length |
| `best_epoch` | Stores the epoch with the best validation loss |
| `best_val_loss` | Stores the lowest validation loss |

The checkpoint can later be loaded to reconstruct the model and perform predictions without training it again.

## 10. Training Results

In the recorded training run, the best checkpoint was achieved at:

| Metric | Result |
|---|---:|
| Best epoch | 13 |
| Best validation loss | 0.2418 |
| Early stopping patience | 5 |
| Maximum epochs | 30 |

The best checkpoint was saved using the validation loss as the selection criterion.

## 11. Conclusion

The LSTM training implementation uses Cross Entropy Loss, the Adam optimizer, batch training, and validation monitoring.

Early stopping was introduced to retain the model with the best validation loss and avoid unnecessary training after validation performance stopped improving.

The resulting checkpoint is used in the separate LSTM evaluation process to measure classification performance on the reserved test dataset.
