import torch
import json
import torch.nn as nn

ckpt = torch.load("first_seq_tagger.pt")

word2idx = ckpt["word2idx"]
tag2idx = ckpt["tag2idx"]
idx2tag = {v: k for k, v in tag2idx.items()}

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
model.load_state_dict(ckpt["model"])
model.eval()

def predict(tokens):
    x = torch.tensor([[word2idx.get(t, 1) for t in tokens]])
    with torch.no_grad():
        logits = model(x)
    preds = logits.argmax(-1)[0].tolist()
    return list(zip(tokens, [idx2tag[p] for p in preds]))

test = ["upgrade","oracle","19c","on","PROD97434"]
print(predict(test))

