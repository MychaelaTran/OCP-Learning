# My OCP notes (lessons 0 to 3)

## The big picture
- **Docker** packs a program and everything it needs into a "lunchbox".
- **Kubernetes** keeps the right number of containers running.
- **OpenShift (OCP)** wraps Kubernetes with a web console, image builds, public web addresses and stricter safety rules.

## Words
| Word | Meaning |
|---|---|
| Image | A frozen lunchbox, ready to copy |
| Container | A copy of an image that was opened and run |
| Dockerfile | The recipe for building an image |
| VM | A pretend computer inside my real one. Images live in there, not in my folder |
| Colima | The tool that runs that VM on my Mac |
| Port | A numbered door on a computer |
| `.sh` file | A to-do list of Terminal commands |

## Every time I start
```bash
cd ~/Desktop/"OCP Learning"
source env.sh      # show the Terminal where the tools are
./start.sh         # turn Docker on
```
When I finish: `./stop.sh`

## Terminal
| Command | What it does |
|---|---|
| `cd folder` | Walk into a folder |
| `ls` | List what is here |
| `cat file` | Show what is in a file |
| `curl address` | Visit a web address from the Terminal |

## Docker commands
| Command | What it does |
|---|---|
| `docker build -t hello:v1 app` | Build an image from the recipe in `app` |
| `docker images` | List images |
| `docker run ... IMAGE` | Make a new container and run it |
| `docker ps` | List running containers (`-a` shows stopped ones too) |
| `docker logs NAME` | Read a container's diary |
| `docker rm -f NAME` | Remove a container, even if running |

### The parts of `docker run`
```bash
docker run -d --name hello -p 5000:8080 -e GREETING=Howdy hello:v1
```
- `-d` run in the background
- `--name hello` name the container
- `-p 5000:8080` tunnel: **my Mac's door : the box's door**
- `-e GREETING=Howdy` pass the box a note (environment variable)
- `--rm` (used with `hello-world`) remove the container when it stops
- Options go **before** the image name

## The Dockerfile
| Line | Meaning |
|---|---|
| `FROM` | The box to start from |
| `COPY` | Put my files in |
| `USER` | Who runs the program (not the all-powerful root) |
| `EXPOSE` | A label saying which door is used. It does not open the tunnel |
| `CMD` | What to do when the box starts |

## Things that tripped me up
- `command not found` for docker: run `source env.sh`.
- `name is already in use`: that container already exists. `docker rm -f NAME` first.
- `docker ps` only looks. It never stops anything.

## Next
Lesson 4: Kubernetes.
