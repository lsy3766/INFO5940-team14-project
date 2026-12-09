"""Start localhost API and UI; Ctrl-C stops both. No data reset or cloud host."""
import subprocess,sys,time,signal

def main():
    children=[]
    try:
        children.append(subprocess.Popen([sys.executable,'-m','uvicorn','app.api:app','--host','127.0.0.1','--port','8000','--no-access-log']))
        children.append(subprocess.Popen([sys.executable,'-m','streamlit','run','app/ui.py','--server.address','127.0.0.1','--server.port','8501','--server.headless','true','--browser.gatherUsageStats','false']))
        print('Open http://127.0.0.1:8501 . Local processes only. Press Ctrl-C to stop.',flush=True)
        while all(p.poll() is None for p in children):time.sleep(0.5)
    except KeyboardInterrupt:pass
    finally:
        for p in children:
            if p.poll() is None:p.terminate()
        for p in children:
            try:p.wait(timeout=5)
            except subprocess.TimeoutExpired:p.kill();p.wait()
if __name__=='__main__':main()
