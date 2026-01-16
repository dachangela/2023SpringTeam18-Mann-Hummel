FROM node:19.7.0
# Set working directory
WORKDIR /app

# install node modules
COPY ["package.json", "package-lock.json", "./"]
RUN npm install --verbose

# Copy all files from current directory to working dir in image
COPY . .

CMD [ "npm", "start"]