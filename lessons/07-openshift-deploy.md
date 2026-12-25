# Lesson 7: Put your app on the internet

Do Lesson 6 first. Run these from the `OCP Learning` folder.

**1. Ask OpenShift to set up a builder.** OpenShift can build images itself:

```bash
oc new-build --name=hello --binary --strategy=docker
```

**2. Send it your `app` folder:**

```bash
oc start-build hello --from-dir=app --follow
```

**3. Run it:**

```bash
oc new-app --image-stream=hello --name=hello
```

**4. Give it a public web address:**

```bash
oc apply -f openshift/route.yaml
```

```bash
oc get route hello
```

Copy the address under `HOST/PORT`, and open it with `https://` in front.
Your app is on the internet. (Anyone with the address can see it.)

**Explore:** in the web console, find your app, click the Pod, read its logs,
and press the arrows to add more copies.

**Change the greeting:**

```bash
oc set env deployment/hello GREETING=Howdy
```

**Clean up:**

```bash
oc delete all -l app=hello
```

```bash
oc delete buildconfig,imagestream hello
```
