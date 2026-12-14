FROM node:20-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN MONGOMS_DISABLE_POSTINSTALL=1 npm ci --omit=dev
COPY src ./src
ENV NODE_ENV=production
USER node
CMD ["node", "src/index.js"]
