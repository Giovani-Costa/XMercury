FROM python:3.14-slim

# Get uv from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency files first for caching
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Copy the rest of the project
COPY . .

# Expose the Django port
EXPOSE 2413

# Start the production server
CMD ["uv", "run", "python", "manage.py", "runserver", "0.0.0.0:2413"]
