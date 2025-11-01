FROM node:20-alpine

WORKDIR /app

# Install deps
COPY package*.json ./
RUN npm install --production

# Copy app source
COPY . .

ENV PORT=5000
EXPOSE 5000

CMD ["npm", "start"]
