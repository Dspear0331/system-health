FROM ubuntu:latest

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
python3 \
python3-pip \
&& rm -rf /var/lib/apt/lists/* 

RUN useradd -m emma
RUN mkdir -p /home/emma/app
RUN chown emma:emma /home/emma/app
USER emma

WORKDIR /home/emma/app


COPY .requirements .
RUN pip3 install --no-cache-dir --user --break-system-packages -r .requirements


COPY --chown=emma:emma system_diagnostics.py .

CMD ["python3","system_diagnostics.py"]