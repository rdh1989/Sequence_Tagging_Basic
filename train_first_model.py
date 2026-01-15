import json
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

# ----------------------------
# Load data
# ----------------------------
with open("./annotation/data/train_v1.json") as f:
    data = json.load(f)

# ----------------------------
# Build vocabularies
# ----------------------------
PAD = "<PAD>"
UNK = "<UNK>"

word2idx = {PAD: 0, UNK: 1}
tag2idx = {}

for item in data:
    for tok in item["tokens"]:
        if tok not in word2idx:
            word2idx[tok] = len(word2idx)
    for tag in item["tags"]:
        if tag not in tag2idx:
            tag2idx[tag] = len(tag2idx)

idx2tag = {v: k for k, v in tag2idx.items()}

# ----------------------------
# Dataset
# ----------------------------
class CRDataset(Dataset):
    def __init__(self, data):
        self.data = data

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        tokens = self.data[idx]["tokens"]
        tags = self.data[idx]["tags"]

        x = [word2idx.get(t, word2idx[UNK]) for t in tokens]
        y = [tag2idx[t] for t in tags]

        return torch.tensor(x), torch.tensor(y)

def collate(batch):
    xs, ys = zip(*batch)
    max_len = max(len(x) for x in xs)

    X, Y, M = [], [], []

    for x, y in zip(xs, ys):
        pad_len = max_len - len(x)
        X.append(torch.cat([x, torch.zeros(pad_len, dtype=torch.long)]))
        Y.append(torch.cat([y, torch.zeros(pad_len, dtype=torch.long)]))
        M.append(torch.cat([torch.ones(len(x)), torch.zeros(pad_len)]))

    return torch.stack(X), torch.stack(Y), torch.stack(M)

loader = DataLoader(CRDataset(data), batch_size=2, shuffle=True, collate_fn=collate)

# ----------------------------
# Model
# ----------------------------
class SeqTagger(nn.Module):
    def __init__(self, vocab_size, tag_count):
        super().__init__()
        self.emb = nn.Embedding(vocab_size, 64, padding_idx=0)
        self.lstm = nn.LSTM(64, 64, batch_first=True, bidirectional=True)
        self.fc = nn.Linear(128, tag_count)

    def forward(self, x):
        e = self.emb(x)
        o, _ = self.lstm(e)
        return self.fc(o)

model = SeqTagger(len(word2idx), len(tag2idx))

# ----------------------------
# Training setup
# ----------------------------
loss_fn = nn.CrossEntropyLoss(reduction="none")
optim = torch.optim.Adam(model.parameters(), lr=0.01)

# ----------------------------
# Train (WEAK MODEL)
# ----------------------------
for epoch in range(10):
    total_loss = 0

    for X, Y, M in loader:
        logits = model(X)
        loss = loss_fn(logits.view(-1, len(tag2idx)), Y.view(-1))
        loss = (loss * M.view(-1)).sum() / M.sum()

        optim.zero_grad()
        loss.backward()
        optim.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1} | Loss: {total_loss:.4f}")

torch.save({
    "model": model.state_dict(),
    "word2idx": word2idx,
    "tag2idx": tag2idx
}, "./model/first_seq_tagger.pt")

print("✅ First weak model trained & saved")
