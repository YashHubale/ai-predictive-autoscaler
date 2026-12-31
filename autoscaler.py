import math, time, os, threading
from flask import Flask, jsonify
from kubernetes import client, config
from train_model import train, traffic
app = Flask(__name__)
state = {'status':'starting'}
model = train()
def loop():
    config.load_incluster_config()
    api = client.AppsV1Api()
    ns = os.getenv('NAMESPACE','predictive-demo')
    t = 2
    while True:
        try:
            current = traffic(t)
            prediction = max(0, round(model.predict([[traffic(t-2),traffic(t-1),current]])[0]))
            desired = max(1,min(4,math.ceil(prediction/45)))
            scale = api.read_namespaced_deployment_scale('workload',ns)
            if scale.spec.replicas != desired:
                api.patch_namespaced_deployment_scale('workload',ns,{'spec':{'replicas':desired}})
            state.update(status='ok', simulated_traffic=current, predicted_traffic=prediction, desired_replicas=desired, step=t)
            t += 1
        except Exception as exc:
            state.update(status='error', error=str(exc))
        time.sleep(10)
@app.get('/metrics')
def metrics():
    return jsonify(state)
@app.get('/')
def home():
    return '''<h1>Predictive Auto-Scaler</h1><p>Simulated traffic; real Kubernetes scaling (1–4 replicas).</p><pre id="out">Loading...</pre><script>async function refresh(){try{document.getElementById('out').textContent=JSON.stringify(await (await fetch('/metrics')).json(),null,2)}catch(e){document.getElementById('out').textContent=String(e)}}refresh();setInterval(refresh,2000)</script>'''
if __name__ == '__main__':
    threading.Thread(target=loop,daemon=True).start()
    app.run(host='0.0.0.0',port=8080)
