# Start from the official Python base image.
FROM python:3.9

# Set the current working directory to /code.
# This is where we'll put the requirements.txt file and the app directory.
WORKDIR /code/event_backend

# Copy the file with the requirements to the /code directory.
COPY ./requirements.txt /code/requirements.txt

# Install the package dependencies in the requirements file.
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the ./app directory inside the /code directory.
# As this has all the code which is what changes most frequently the Docker cache won't be used for this or any following steps easily.
COPY . .

# Command to Run Uvicorn Server, --port is port number to open for connections, --host 0.0.0.0 specifies to use default local host to run, --ssl keyfile --ssl certfile, --ssl ca certs are all files used to create https connection and permit server to communicate using tls.
CMD ["uvicorn", "event_main:app", "--port", "443", "--host", "0.0.0.0", "--ssl-keyfile", "/code/sd-vm02.csc.ncsu.edu.key", "--ssl-certfile", "/code/sd-vm02.csc.ncsu.edu.crt", "--ssl-ca-certs", "/code/incommon.crt"]