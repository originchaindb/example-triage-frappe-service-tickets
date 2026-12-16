# Triage Frappe service tickets

**Equipment services** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3806) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#triage-frappe-service-tickets)

**Which service requests should the team see first?** A service desk in Frappe has urgent issues mixed with completed work. A small review queue keeps closed tickets off the morning board.

Imagine two trays. First put away finished jobs. Then collect the remaining cards marked high priority.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-triage-frappe-service-tickets.git
cd example-triage-frappe-service-tickets
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | state | priority |
| --- | --- | --- |
| I1 | Open | High |
| I2 | Closed | High |
| I3 | Open | Low |
| I4 | Open | High |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.issues` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, state, priority
FROM unishop.issues
ORDER BY id;
```

Read the status and priority side by side. I two is high priority but already closed.

### 2. Answer the question

```sql
SELECT id
FROM unishop.issues
WHERE state = 'Open'
AND priority = 'High'
ORDER BY id;
```

Keep open and high together. The first and fourth requests qualify. The project includes a read only preview for a Frappe site with the Issue document type.

```json
[
  {
    "id": "I1"
  },
  {
    "id": "I4"
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Compare the OriginChainDB sample with a read-only [Frappe](https://docs.frappe.io/framework/user/en/api/rest) preview. Set up `FRAPPE_URL` for your trusted HTTPS Frappe site, `FRAPPE_KEY` and `FRAPPE_SECRET` with read access to Issue. The example reads ten ticket status and priority pairs only. Run `python explore.py` to see the sample without external calls. Use `python explore.py --fetch` only to request a live preview. The sample tool never uploads the results to your database or sends the practice records to the service. Keep tokens in a private environment. Use a test account and review the provider’s rate and usage limits.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Try changing the first ticket to closed. The queue should shrink without losing the original record.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
