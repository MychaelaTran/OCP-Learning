# Lesson 2: Run your first box

Docker needs a tiny Linux computer hidden inside your Mac. A tool called **Colima** provides it.
Turn it on (takes a minute or two):

```bash
./start.sh
```

Say hello:

```bash
docker run --rm hello-world
```

Docker downloaded an **image**, made a **container** from it, ran it, and threw it away (`--rm`).

Now run a web server and leave it on:

```bash
docker run -d --name web -p 8081:80 nginx:alpine
```

- `-d` run in the background
- `--name web` call it "web"
- `-p 8081:80` your Mac's door 8081 leads to the box's door 80

Open http://localhost:8081 in your browser. That page comes from inside the box!

Look at your running boxes:

```bash
docker ps
```

Read its diary:

```bash
docker logs web
```

Throw it away:

```bash
docker rm -f web
```

**Try it:** run it again on door 9000. Which number do you change?
