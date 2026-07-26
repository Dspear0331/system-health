# System Diagnostics CLI

A lightweight, Dockerized Python tool designed to monitor low-level host system metrics, including CPU usage, RAM allocation, and mounted storage drives. Built with Python 3 and Docker to ensure consistent, isolated execution across any host system.

---

## Features

- **CPU Monitoring**: Measures real-time host CPU utilization.
- **RAM Tracking**: Calculates current RAM usage against total available memory in GiB.
- **Disk Usage Inspection**: Dynamically inspects host storage partitions and displays total capacity, available space, and percentage used.
- **Containerized Isolation**: Runs cleanly inside Docker without polluting the host's local Python environment.

---

## Prerequisites

Before running this project, ensure you have the following installed on your machine:

- **Docker** (v20.10 or higher)
- **Git**

---

## Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/your-username/system-diagnostics.git](https://github.com/your-username/system-diagnostics.git)
cd system-diagnostics

```

### 2. Build the Docker Image

Build the container image using the included `Dockerfile`:

```bash
docker build -t system-diagnostics .

```

> **Note:** If you are updating dependencies or code and want a completely fresh build, add the `--no-cache` flag:
> ```bash
> docker build --no-cache -t system-diagnostics .
> 
> ```
> 
> 

---

## Usage

To accurately scan the host system's hardware and storage partitions, run the container with elevated host privileges:

```bash
sudo docker run --rm --privileged -v /:/host_root:ro system-diagnostics

```

### Flag Breakdown

| Flag | Description |
| --- | --- |
| `--rm` | Automatically removes the container upon exit to keep your machine clean. |
| `--privileged` | Grants the container low-level hardware access to read host CPU/RAM metrics. |
| `-v /:/host_root:ro` | Mounts the host's root filesystem inside the container as **read-only** (`:ro`) so disk space can be inspected safely. |

---

## Expected Output

When executed successfully, you should see output formatted similar to this:

```text
--- System Health Report ---
------ CPU Usage ---------
12.5%
--------- RAM --------
6.42 GiB / 15.48 GiB total
-------- Disk Usage -----------
Mount: /                  | Total:  233.47 GiB | Free:  112.30 GiB | Used:  51.9%
Mount: /boot              | Total:    0.98 GiB | Free:    0.45 GiB | Used:  54.1%

```

---

## Project Structure

```text
system-diagnostics/
├── .dockerignore          # Excludes unnecessary files from Docker builds
├── .gitignore             # Keeps untracked environment and local files out of Git
├── Dockerfile             # Container build definition
├── README.md              # Project documentation
├── requirements.txt       # Python dependencies (psutil, fastapi)
└── system_diagnostics.py  # Main Python diagnostic script

```

---

## Tech Stack

* **Python 3**
* **psutil** (Hardware monitoring)
* **Docker** & **Ubuntu Linux**

> **Note:** The `main` branch currently contains only the CLI tool. The `new-features` branch is under active development to add API support, and will be merged into `main` once complete.
