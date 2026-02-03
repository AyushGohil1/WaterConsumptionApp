from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth, water_usage

app = FastAPI(
    title="Water Usage Calculator API",
    description="API for tracking daily water usage with authentication",
    version="1.0.0"
)

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(water_usage.router)

@app.get("/")
def root():
    return {
        "message": "Water Usage Calculator API",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
