# Lesson 4: The robot manager

We use **kind** ("Kubernetes in Docker") to make a practice cluster on your Mac.
`kubectl` is how you talk to the robot.

Make the cluster (a few minutes the first time):

```bash
kind create cluster --name learn
```

See your "school". There is one classroom:

```bash
kubectl get nodes
```

If it says `NotReady`, it is still waking up. Wait half a minute and ask again.

The cluster cannot see your Mac's images until you hand one over:

```bash
kind load docker-image hello:v1 --name learn
```

Now read [k8s/deployment.yaml](../k8s/deployment.yaml). It says "keep 2 copies". Hand it over:

```bash
kubectl apply -f k8s/deployment.yaml
```

```bash
kubectl get pods
```

Wait until both say `Running`. Now be naughty and delete them all:

```bash
kubectl delete pod -l app=hello
```

```bash
kubectl get pods
```

New ones appeared, with new names. **That is the whole magic of Kubernetes.**

**Try it:**

```bash
kubectl scale deployment hello --replicas=4
```

How many Pods are there now?
