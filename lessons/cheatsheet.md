# Cheat sheet

| I want to... | Docker | Kubernetes / OpenShift (`oc` also works) |
|---|---|---|
| See what is running | `docker ps` | `kubectl get pods` |
| Read the diary | `docker logs NAME` | `kubectl logs PODNAME` |
| Go inside | `docker exec -it NAME sh` | `kubectl exec -it PODNAME -- sh` |
| Find out what went wrong | `docker inspect NAME` | `kubectl describe pod PODNAME` |
| Delete | `docker rm -f NAME` | `kubectl delete -f FILE.yaml` |

Every new Terminal window: `source env.sh`. Switch on: `./start.sh`. Switch off: `./stop.sh`.

## Removing everything later
`colima delete` removes the tiny Linux computer. After that you can drag the `ocp-tools`
folder in your home folder to the Trash.
