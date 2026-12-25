# Start from a box that already has Python in it.
FROM python:3.13-alpine
# Copy our program into the box.
COPY server.py /app/server.py
# Do not run as the all-powerful "root" user (OpenShift forbids it).
USER 1001
# The program listens on this door.
EXPOSE 8080
# What to do when the box is switched on.
CMD ["python", "/app/server.py"]
