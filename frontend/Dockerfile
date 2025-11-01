FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM node:20-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
COPY --from=builder /app/package*.json ./
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/public ./public
COPY --from=builder /app/next.config.ts ./
COPY --from=builder /app/src ./src
COPY --from=builder /app/node_modules ./node_modules
# Do NOT run `npm install` in the runner: that would reinstall in production mode
# and remove devDependencies (like typescript) needed at runtime to load next.config.ts
EXPOSE 3000
CMD ["npm", "start"]
