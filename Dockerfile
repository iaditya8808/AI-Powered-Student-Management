# BASE IMAGE

FROM python:3.10-slim

# setting working directory inside the Docker container
WORKDIR /app

# this above instruction is equivalent to cd /app
# if /app doesn't exist, Docker will create it
# next commands COPY , RUN, CMD will executee relative to /app

COPY requirements.txt .
# copy file from local host machine -----> Docker container
# host machine: ./requirements.txt
# container: /app/requirements.txt
#What is this dot ? dot mean current working directory (/app)

RUN pip install --no-cache-dir -r requirements.txt

# -r means reuirements  file
# -r tells pip to install all the packages metioned in this
# -r allows pip to read line and install it automatically
# by default, pip stores package cache
# -no-cache-dir means we diallow package cache. why?
# save space in the container, reduce the size of Docker Image
# no unnecessary cache inside the container

COPY . .

# copies entire project directory(host machine) into container
# first dot means entire project directory on our host machine
# second dot refers to current directory of Container (/app)

EXPOSE 8000
#uvicorn fastapi port number

CMD ["uvicorn", "main:app", "--host", "0.0.0.0","--port","8000"]

# if we use --host 127.0.0.1, app only listen INSIDE the container
# if we use --host 0.0.0.0, app listen on ALL network interfaces ----. accessible outside the container
# without this, app will not work from browser (outside the container)
# this command will run when we ise DOCKER RUN in Docker software
# not run during "DOCKER BUILD"