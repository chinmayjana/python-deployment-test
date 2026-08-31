# Python Deployment Test

A simple Flask application created to test the EasySolveAI DeploymentService.

## Features

- Python runtime
- Flask web server
- Health check endpoint
- Environment variable testing
- Gunicorn production server

## Endpoints

### Home

GET /

Returns a simple deployment success page.

### Health

GET /health

Returns:

```json
{
  "status": "ok",
  "message": "Python deployment is healthy"
}