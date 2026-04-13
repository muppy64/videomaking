FROM python:3.11-slim

# Install ffmpeg and clean up apt cache to save space
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install dependencies first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all source files
COPY . .

# Ensure working directories exist
RUN mkdir -p assets drafts scratch

# Render dynamically assigns a PORT environment variable. 
# We need to tell Streamlit to run on exactly this port instead of default 8501.
CMD sh -c "streamlit run app.py --server.port $PORT --server.address 0.0.0.0"
