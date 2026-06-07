# Verification Report

## MemoryEngine bridge

Command:

```bash
cd ~/projects/_active/memory-engine-lab
python3 -m unittest -q && python3 src/memory_space_adapter.py --memory-space /home/donnahs/projects/_active/nova-memory-space --out datasets/nova_memory_space_real.json --reports reports/real-memory-space
```

Result:

```text
Ran 17 tests in 0.548s
OK
best_method: frustum_tfidf_task_cone
report: reports/real-memory-space/benchmark_report.md
```

## Customer Support Agent MVP

Commands:

```bash
cd ~/projects/_active/customer-support-agent-mvp
node --check support_agent.logic.js
node --check app.js
node test.js
curl -I http://127.0.0.1:8845/
```

Result:

```text
All customer support agent tests passed.
HTTP/1.0 200 OK
[OK] UI title served
[OK] logic served
```

Live local URL:

```text
http://127.0.0.1:8845
http://192.168.0.7:8845
```

Package:

```text
packages/customer-support-agent-mvp.zip
unzip test: No errors detected
```
