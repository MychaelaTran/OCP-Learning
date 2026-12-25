# Lesson 0: The big picture

## A lunchbox
You made a program. It works on your computer. On your friend's computer it breaks,
because their computer is set up differently.

So you pack the program **and everything it needs** into a lunchbox.
Now it works the same everywhere.

| Grown-up word | Kid word |
|---|---|
| **Image** | The recipe for a lunchbox, frozen and ready to copy |
| **Container** | A real lunchbox made from that recipe, open and in use |
| **Docker** | The tool that makes and opens lunchboxes |

## Lots of lunchboxes
Now you have 100 lunchboxes. Who makes sure they are all there? Who replaces a dropped one?

**Kubernetes** is a robot manager. You say "I want 3 of these, always."
It counts. If one disappears, it makes another.

| Grown-up word | Kid word |
|---|---|
| **Cluster** | The whole school |
| **Node** | One classroom (one computer) |
| **Pod** | One desk holding a lunchbox (usually one container) |
| **Deployment** | The note saying "keep 3 of these" |
| **Service** | One phone number that reaches any of the 3 |

## OpenShift
**OpenShift** is Kubernetes with a nice school built around it: a website with buttons,
stricter safety rules, a machine that builds your images, and public web addresses.

Everything you learn about Kubernetes also works in OpenShift.

## Check yourself
1. What is the difference between an image and a container?
2. If a Pod disappears, who makes a new one?

(Answers: an image is the recipe, a container is the running thing. Kubernetes,
because your Deployment asked for a number of copies.)
