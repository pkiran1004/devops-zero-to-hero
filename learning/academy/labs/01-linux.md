# Lab 01: Local service diagnosis

Prerequisites: Python 3, curl, ss, two terminals. Create a disposable directory. In terminal A:
```bash
mkdir -p ~/devops-lab/diagnosis
cd ~/devops-lab/diagnosis
printf 'ok\n' > index.html
python3 -m http.server 8087 --bind 127.0.0.1
```
Terminal B:
```bash
ss -ltn | grep 8087
curl -i http://127.0.0.1:8087/
curl -i http://127.0.0.1:8087/missing
curl --max-time 2 http://127.0.0.1:8088/ || echo connection-failed
```
Expected: listener, 200, 404, refused/failed connection if port 8088 unused. Stop A with Ctrl+C; repeat first curl. Explain application vs transport failure. Record process and listener evidence. Cleanup: remove only created index.html or keep it as lab evidence. Extension: inspect CPU, memory, inodes with uptime/free/df; do not induce host resource exhaustion.
