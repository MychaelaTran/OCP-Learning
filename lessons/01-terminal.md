# Lesson 1: The Terminal

The Terminal is a place where you **type** what you want instead of clicking.

Open it: press `Command + Space`, type `Terminal`, press `Return`.

Type each line, then press `Return`.

Go into your learning folder (`cd` means "change directory", or "walk into this folder"):

```bash
cd ~/Desktop/"OCP Learning"
```

Look around (`ls` means "list"):

```bash
ls
```

Tell the Terminal where your new tools are. **Do this in every new Terminal window:**

```bash
source env.sh
```

Check that it worked:

```bash
docker --version
```

If you see `command not found`, you skipped `source env.sh`.

Handy keys: `Up arrow` brings back the last command. `Control + C` stops whatever is running.
