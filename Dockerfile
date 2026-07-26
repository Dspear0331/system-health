FROM ubuntu:latest
#avoid interactive startups
ENV DEBIAN_FRONTEND=noninteractive

#Build system dependices
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/* 

# Copy requirements and install system-wide
COPY requirements.txt .
RUN pip3 install --no-cache-dir --break-system-packages -r requirements.txt

#chage working dir and add script
WORKDIR /app
COPY system_diagnostics.py .

#this is  for the cli tool replacing for api cal
# CMD ["python3", "system_diagnostics.py"]
#allows us to view output on host borwser
CMD ["uvicorn", "system_diagnostics:app", "--host", "0.0.0.0", "--port", "8000"]