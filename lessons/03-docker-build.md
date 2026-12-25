# Lesson 3: Build your own box

Look at [app/server.py](../app/server.py): a tiny program that says hello.
Look at [app/Dockerfile](../app/Dockerfile): the recipe that packs it into an image.

Build it. `-t hello:v1` is the name tag. `app` is the folder with the recipe.

```bash
docker build -t hello:v1 app
```

Run it:

```bash
docker run -d --name hello -p 8080:8080 hello:v1
```

Ask it something:

```bash
curl http://localhost:8080
```

You see `Hello from` and a jumble of letters. That jumble is the container's name for itself.

Clean up:

```bash
docker rm -f hello
```

**Try it:** change what `GREETING` says without editing the code:

```bash
docker run -d --name hello -p 8080:8080 -e GREETING=Howdy hello:v1
```

Then `curl` again, and remove it again.
