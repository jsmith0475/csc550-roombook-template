# RoomBook container. Read this file in Sprint 0; you'll write your own in Session 24.
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY roombook/ roombook/

# Port 8000, not 5000: macOS uses 5000 for AirPlay.
EXPOSE 8000
ENV ROOMBOOK_AUTOSTART=1
CMD ["flask", "--app", "roombook.app", "run", "--host", "0.0.0.0", "--port", "8000"]
