# Multi-stage Dockerfile for Next.js Todo App with Optimized Layer Caching

# Stage 1: Install dependencies with optimized caching
FROM node:18-alpine AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app

# Copy package files first to leverage Docker layer caching
# This layer will only rebuild if package.json or package-lock.json changes
COPY package.json package-lock.json ./

# Install dependencies - this will be cached unless package files change
RUN npm ci --only=production --prefer-offline --no-audit

# Stage 2: Build the application
FROM node:18-alpine AS builder
WORKDIR /app

# Copy installed dependencies from previous stage
COPY --from=deps /app/node_modules ./node_modules

# Copy source code AFTER dependencies to avoid reinstalling when source changes
COPY . .

# Set environment variables for build
ENV NODE_ENV=production

# Build the Next.js app with standalone output
# This will only rerun when source code changes, not when package.json changes
RUN npm run build

# Stage 3: Production image with minimal footprint
FROM node:18-alpine AS runner
WORKDIR /app

# Create non-root user for security
RUN addgroup --system --gid 1001 nodejs && \
    adduser --system --uid 1001 nextjs

# Copy the standalone output from the builder stage
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./ 
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./static

# Switch to non-root user
USER nextjs

# Expose port
EXPOSE 3000

# Set environment variables
ENV PORT=3000
ENV HOSTNAME=0.0.0.0

# Start the application
CMD ["node", "server.js"]