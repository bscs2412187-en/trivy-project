# Trivy Lab Project - Vulnerability Scanning of a Containerized Flask App

Simple Student Management System (Flask) used to demonstrate Trivy image and filesystem scans.

- `Dockerfile.vulnerable` + `requirements-old.txt`: deliberately old base image and libraries (before scan)
- `Dockerfile` + `requirements.txt`: updated base image and libraries (after scan)

Build:
    docker build -f Dockerfile.vulnerable -t student-app:vulnerable .
    docker build -t student-app:fixed .
