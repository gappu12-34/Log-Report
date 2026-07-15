FROM python:3.12-slim@sha256:<approved_digest>

WORKDIR /app

COPY access.log /app/access.log
COPY instruction.md /app/instruction.md

RUN pip install --no-cache-dir pytest

CMD ["/bin/bash"]