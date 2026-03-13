# Automated Infrastructure Provisioning System

Automated Infrastructure Provisioning System • Built a full-stack internal developer platform using Python and Vue.js to automate the provisioning of cloud resources on AWS. Designed a RESTful API that interfaces with Terraform to spin up on-demand test environments, reducing developer wait time by 50%. Implemented role-based access control and audit logging to ensure security compliance for infrastructure changes.

## Setup and Run Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- Terraform 1.0+
- AWS CLI configured with appropriate permissions

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at http://localhost:8000

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   The app will be available at http://localhost:5173

### Terraform Setup
1. Navigate to the terraform directory:
   ```bash
   cd terraform
   ```
2. Initialize Terraform:
   ```bash
   terraform init
   ```
3. Plan the infrastructure:
   ```bash
   terraform plan
   ```
4. Apply the infrastructure:
   ```bash
   terraform apply
   ```

### Database
The backend uses SQLite for simplicity. The database file will be created automatically on first run.

### Testing
Run backend tests:
```bash
cd backend
pytest
```

### Docker (Optional)
To run with Docker:
```bash
docker-compose up --build
```