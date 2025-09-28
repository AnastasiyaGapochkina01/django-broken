FROM python:3.12
WORKDIR /src
COPY ./ .
RUN apt update && apt install -y nano
