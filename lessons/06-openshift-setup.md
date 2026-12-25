# Lesson 6: Get an OpenShift

A real OpenShift is too big for this Mac: it has 8 GB of memory, and running OpenShift
locally needs more than that once macOS takes its share. So we borrow one from Red Hat,
free, in the **Developer Sandbox**. It lasts 30 days, so start when you reach this lesson.

1. Go to https://developers.redhat.com/developer-sandbox
2. Make a free Red Hat account. They will ask you to verify your phone number.
3. Start the sandbox and open the OpenShift **web console** (the website with buttons).
4. Click your name (top right), then **Copy login command**, then **Display Token**.
5. Copy the `oc login --token=... --server=...` line and paste it into your Terminal
   (after `source env.sh`).

That token is like a password. Do not save it in this folder or share it.

Check who you are and where you are:

```bash
oc whoami
```

```bash
oc project
```

A **project** is your own private room in the big school.
`oc` is `kubectl` with extra OpenShift powers.
