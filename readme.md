📦 Phase-1 Dummy CR Dataset (RAW TEXT)
🧾 CR-001
Upgrade Oracle 19c on prod-db-01
1. Stop database service
2. Take backup
3. Apply patch
4. Start database service
5. Verify application

🧾 CR-002
Restart MySQL 8.0 service on test-db-02
1. Stop mysql service
2. Clear cache
3. Start mysql service
4. Validate connection
5. Close change

🧾 CR-003
Install Oracle 21c on stage-db-01
1. Prepare server
2. Install binaries
3. Configure database
4. Run health check
5. Notify stakeholders

🧾 CR-004 (Version list case)
Upgrade database software
Supported versions
1. Oracle 19c
2. Oracle 18c
3. Oracle 12c
4. Proceed with upgrade

🧾 CR-005
Patch Oracle database on prod-db-03
Version details
1. Oracle 19c
2. Restart services
3. Monitor logs
4. Complete change

🧾 CR-006
Rollback Oracle patch on prod-db-01
1. Stop database
2. Restore backup
3. Start database
4. Validate data
5. Inform users

🧾 CR-007
Upgrade MySQL 5.7 on qa-db-04
1. Stop mysql
2. Upgrade binaries
3. Start mysql
4. Test queries
5. Update documentation

🧾 CR-008
Database maintenance activity
Target servers
1. prod-db-01
2. prod-db-02
3. prod-db-03
4. Perform health check

🧾 CR-009 (Minimal context)
Supported versions
1. 19c
2. 18c
3. 12c
4. Select target version

🧾 CR-010 (Mixed wording)
Apply security patch
Oracle database prod-db-05
1. Stop services
2. Apply PSU patch 19c
3. Start services
4. Validate application

✅ What This Dataset Covers (Important)
| Pattern            | Covered             |
| ------------------ | ------------------- |
| Software names     | oracle, mysql       |
| Versions           | 19c, 21c, 8.0, 5.7  |
| Servers            | prod-db-xx, test-db |
| Step lists         | yes                 |
| Version-only lists | yes                 |
| Mixed formatting   | yes                 |

We will take CR-001 only:

Upgrade Oracle 19c on prod-db-01
1. Stop database service
2. Take backup
3. Apply patch
4. Start database service
5. Verify application


And we will do, slowly:

Preprocess (lowercase, clean)

Tokenize (decide exact tokens)

Manually assign tags

Show final CSV + JSON

👉 After this:

auto-tagging will make sense
model training will make sense
embeddings will make sense

CR-001 (RAW INPUT)
Upgrade Oracle 19c on prod-db-01
1. Stop database service
2. Take backup
3. Apply patch
4. Start database service
5. Verify application


This is exactly how it comes from ServiceNow.

✅ STEP 1 — PREPROCESSING (Manual but Deterministic)
Rule decisions (we freeze them now)

lowercase everything

do NOT remove numbers

keep 1. as a token

keep server names intact

After preprocessing
upgrade oracle 19c on prod-db-01
1. stop database service
2. take backup
3. apply patch
4. start database service
5. verify application


👉 Nothing smart yet. Just cleaning.

✅ STEP 2 — TOKENIZATION (MOST IMPORTANT STEP)

Now we decide tokens explicitly.
These tokens must be exactly the same every time.

Final token list (this is FIXED)
upgrade
oracle
19c
on
prod-db-01
1.
stop
database
service
2.
take
backup
3.
apply
patch
4.
start
database
service
5.
verify
application


Pause here ⛔
Make sure this feels reasonable.

prod-db-01 → ONE token ✅

1. → ONE token ✅

database service → TWO tokens ✅

✅ STEP 3 — TAG SET (Already Frozen)

We use ONLY these tags:

O
B-SOFTWARE
B-VERSION
B-SERVER
B-STEP


Nothing else exists.

✅ STEP 4 — MANUAL ANNOTATION (THIS IS THE CORE)

Now we manually attach ONE tag per token.

| Token       | Tag        | Reason        |
| ----------- | ---------- | ------------- |
| upgrade     | O          | normal verb   |
| oracle      | B-SOFTWARE | software name |
| 19c         | B-VERSION  | version       |
| on          | O          | filler word   |
| prod-db-01  | B-SERVER   | server name   |
| 1.          | B-STEP     | step marker   |
| stop        | O          | action        |
| database    | O          | generic       |
| service     | O          | generic       |
| 2.          | B-STEP     | step marker   |
| take        | O          | action        |
| backup      | O          | generic       |
| 3.          | B-STEP     | step marker   |
| apply       | O          | action        |
| patch       | O          | generic       |
| 4.          | B-STEP     | step marker   |
| start       | O          | action        |
| database    | O          | generic       |
| service     | O          | generic       |
| 5.          | B-STEP     | step marker   |
| verify      | O          | action        |
| application | O          | generic       |


👉 This is ground truth.
Model will believe whatever you write here.

✅ STEP 5 — FINAL TRAINING FORMAT (What Model Sees)
CoNLL-style (token + tag)
upgrade        O
oracle         B-SOFTWARE
19c            B-VERSION
on             O
prod-db-01     B-SERVER
1.             B-STEP
stop           O
database       O
service        O
2.             B-STEP
take           O
backup         O
3.             B-STEP
apply          O
patch          O
4.             B-STEP
start          O
database       O
service        O
5.             B-STEP
verify         O
application    O

🎉
You have just created ONE COMPLETE, CORRECT training sample.


Start auto-tagging rules based
FastAPI application for Data Annoatation 
Architecture (Simple & Correct)
Browser (HTML + JS)
   ↓
FastAPI
   ├─ tokenizer
   ├─ annotation save
   └─ data export
📁 Project Structure
sequence_annotator/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── script.js
├── annotations/
│   └── CR-001.json

pip install fastapi uvicorn jinja2

uvicorn annotation.app:app --reload

# Model Trai ning 
🧠 Step 1 — Define the Problem (No Code Yet)

Input: sequence of tokens

Output: sequence of tags (same length)

Learning type: supervised sequence tagging

We will use:

Embedding layer
BiLSTM
Linear classifier
That’s it.

🛠 Step 2 — Minimal Training Code (WORKING & SMALL)

(venv) PS D:\sequence-tagging> python .\train_first_model.py
Epoch 1 | Loss: 6.2488
Epoch 2 | Loss: 2.7112
Epoch 3 | Loss: 0.8400
Epoch 1 | Loss: 6.2488
Epoch 2 | Loss: 2.7112
Epoch 3 | Loss: 0.8400
Epoch 3 | Loss: 0.8400
Epoch 4 | Loss: 0.2049
Epoch 5 | Loss: 0.0417
Epoch 6 | Loss: 0.0150
Epoch 7 | Loss: 0.0081
Epoch 8 | Loss: 0.0048
Epoch 9 | Loss: 0.0034
Epoch 10 | Loss: 0.0027
✅ First weak model trained & saved
(venv) PS D:\sequence-tagging>

(venv) PS D:\sequence-tagging> python .\predict.py
[('upgrade', 'O'), ('oracle', 'B-SOFTWARE'), ('19c', 'B-VERSION'), ('on', 'O'), ('prod-db-01', 'B-SERVER')]
(venv) PS D:\sequence-tagging>