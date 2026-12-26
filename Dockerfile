# Fennmoor reports API: an invented demo service with synthetic data.
# Built from the base image in base/, so a build needs no network.
FROM fennmoor/py-base:1
WORKDIR /app
COPY fennmoor /app/fennmoor
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "fennmoor.main:app", "--host", "0.0.0.0", "--port", "8000"]
