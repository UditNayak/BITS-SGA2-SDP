# Part B: Containerization with Docker

This directory contains a simple **Python Flask web application** containerized using **Docker** as part of the **BITS Pilani – SGA2 (Software Development Practices)** assignment.


## Application Overview

A lightweight web application built with **Flask** that demonstrates **containerization principles**.  
The app provides three endpoints:

- `/` → Displays a welcome message  
- `/health` → Returns application health status in JSON format  
- `/info` → Returns application and author details  

## Application Preview

### 🏠 Home Page
![Home Page](./images/home_page.png)

### 🩺 Health Endpoint
![Health Endpoint](./images/health.png)

### ℹ️ Info Endpoint
![Info Endpoint](./images/info.png)

## File Structure

```
B-Containerization/
│
├── images/
│   ├── home_page.png
│   ├── health.png
│   └── info.png
│
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```


## Prerequisites

- **Docker** installed and running on the system  
- **Docker Hub** account (for pushing images)  



## Build & Run Instructions

### 1. Build the Docker Image
```bash
docker build -t flask-app .
```

### 2. Run the Docker Container
```bash
docker run -d -p 5001:5001 flask-app
```

### 3. Access the Application
- **Home Page:** http://localhost:5001/
- **Health Check:** http://localhost:5001/health
- **Info Page:** http://localhost:5001/info
