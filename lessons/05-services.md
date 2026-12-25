# Lesson 5: Finding your app, changing it, fixing it

Pods come and go, so their addresses change. A **Service** is one steady phone number.

```bash
kubectl apply -f k8s/service.yaml
```

Open a tunnel from your Mac to the Service. This keeps running:

```bash
kubectl port-forward service/hello 8080:8080
```

In a **second** Terminal window:

```bash
curl http://localhost:8080
```

Stop the tunnel with `Control + C`.

## Change the app
In `k8s/deployment.yaml`, change `"Hello"` to `"Howdy"`, save, and run:

```bash
kubectl apply -f k8s/deployment.yaml
```

Kubernetes swaps the old Pods for new ones, a few at a time.

## Fixing things (the most useful skill)
Break it on purpose:

```bash
kubectl set image deployment/hello hello=hello:oops
```

```bash
kubectl get pods
```

A new Pod is stuck. Ask why, and read the `Events` at the bottom:

```bash
kubectl describe pod -l app=hello
```

Undo it:

```bash
kubectl rollout undo deployment/hello
```

A `Warning` about `last-applied-configuration` may appear. It is fine to ignore here.

Detective tools, in order: `get` (what is there?), `describe` (what happened?), `logs` (what did the app say?).

## Finished for today
Throw the practice cluster away and switch off:

```bash
kind delete cluster --name learn
```

```bash
./stop.sh
```
