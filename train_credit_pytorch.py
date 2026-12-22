# Exact code from PDF Report: Appendix A (Pages 56-60)
# Neural Network (Logistic Regression via PyTorch) for Fraud Detection

try:
    import torch
    import torch.nn as nn
    import numpy as np
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from tqdm import tqdm
    import os

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    credit_path = os.path.join(BASE_DIR, "credit.csv")

    print("[1] Loading credit.csv for PyTorch Neural Network model...")
    data = pd.read_csv(credit_path)

    input_vars = data[["amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest"]]
    target_vars = data[["isFraud"]]
    print(f"Data counts: {len(input_vars)}, {len(target_vars)}")

    input_ar = np.array(input_vars)
    target_ar = np.array(target_vars)
    print("Inputs shape:", input_ar.shape)
    print("Targets shape:", target_ar.shape)

    inputs_train, inputs_test, targets_train, targets_test = train_test_split(
        input_ar, target_ar, test_size=0.20, random_state=42
    )

    inputs_train = torch.from_numpy(inputs_train.astype(np.float32))
    inputs_test = torch.from_numpy(inputs_test.astype(np.float32))
    targets_train = torch.from_numpy(targets_train.astype(np.float32))
    targets_test = torch.from_numpy(targets_test.astype(np.float32))

    # Neural Network architecture from report page 56 & 58
    class LogisticRegression(nn.Module):
        def __init__(self, no_of_features):
            super(LogisticRegression, self).__init__()
            self.linear1 = nn.Linear(no_of_features, 10)
            self.relu = nn.ReLU()
            self.linear2 = nn.Linear(10, 1)
            self.sigmoid = nn.Sigmoid()

        def forward(self, targets_train):
            out = self.linear1(targets_train)
            out = self.relu(out)
            out = self.linear2(out)
            out = self.sigmoid(out)
            return out

    model = LogisticRegression(no_of_features=4)
    loss_fn = nn.BCELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    num_epochs = 15 * 5  # 75 epochs as per Page 58

    print("\n[2] Training PyTorch Logistic Regression Model...")
    loss_hist = []
    acc_hist = []
    for epoch in tqdm(range(num_epochs)):
        targets_preds = model(inputs_train)
        loss = loss_fn(targets_preds, targets_train)

        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        if (epoch + 1) % 15 == 0:
            with torch.no_grad():
                targets_preds = model(inputs_test)
                targets_preds_cls = targets_preds.round()
                acc = targets_preds_cls.eq(targets_test).sum() / float(inputs_test.shape[0])
                loss_hist.append(loss.item())
                acc_hist.append(acc.item())
                print(f"Epoch: {epoch + 1}, Loss: {loss.item():.4f}, ACC: {acc.item():.4f}")

    # Save model as specified on page 60
    pth_path = os.path.join(BASE_DIR, "credit_card_4-1.pth")
    torch.save(model, pth_path)
    print(f"\nSaved PyTorch model to: {pth_path}")

    # Inference function from page 60
    def predict_value(inputs):
        if len(inputs) == 4:
            inp = np.array(inputs)
            inp = torch.from_numpy(inp.astype(np.float32))
            main_model = torch.load(pth_path)
            main_model.eval()
            with torch.no_grad():
                pred = main_model(inp)
                value = pred.item()
            if value < 0.5:
                print("Prediction: No Fraud")
                return "No Fraud"
            else:
                print("Prediction: Its a Fraud")
                return "Its a Fraud"
        else:
            print("length not matchd!")
            return "Some errors in input found!!"

    # Test sample inference from page 60
    sample_input = [9839.64, 170136.0, 160296.36, 0.0]
    print(f"Testing sample {sample_input}:")
    predict_value(sample_input)

except ImportError:
    print("[NOTE] PyTorch is not currently installed in this environment.")
    print("To run the PyTorch model, install it with: pip install torch")
    print("The Decision Tree model (model.joblib) from pages 60-63 is already fully operational and powering the web interface!")
