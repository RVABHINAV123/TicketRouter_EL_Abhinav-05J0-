
# syntax=docker/dockerfile:1
FROM python:3.11-slim AS model
ADD --checksum=sha256:e8a19b7936f695aad6ca455677561ce527b4e2041ce3dabfc34b06aaa7078632 https://github.com/RVABHINAV123/TicketRouter_EL_Abhinav-05J0-/releases/download/model-v1.0.0/ticketrouter-model-v1.zip /tmp/model.zip
RUN python -m zipfile -e /tmp/model.zip /model

FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV OMP_NUM_THREADS=1 MKL_NUM_THREADS=1

# Install application dependencies
COPY requirements-serve.txt .

RUN pip install --no-cache-dir -r requirements-serve.txt

# Install CPU-only PyTorch
RUN pip install --no-cache-dir \
    torch --index-url https://download.pytorch.org/whl/cpu

# Copy backend and model source code
COPY app/ ./app/
COPY src/ ./src/

# Both Render and Actions build from the same checksummed model release.
COPY --from=model /model/ ./models/

# Render provides PORT at runtime
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
