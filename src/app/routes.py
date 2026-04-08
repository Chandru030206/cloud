import uuid
from datetime import datetime
from fastapi import APIRouter, Request, Form, HTTPException, Depends, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pydantic import BaseModel
from src.app.prediction_service import prediction_service
from src.app.auth import get_db, User, Prediction, hash_password, verify_password
from src.utils.logger import logger
from pathlib import Path

# Setup templates
BASE_DIR = Path(__file__).resolve().parent.parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter()

# Helper for current user (Mock Session)
async def get_current_user(request: Request, db: Session = Depends(get_db)):
    username = request.cookies.get("session_user")
    if not username:
        return None
    return db.query(User).filter(User.username == username).first()

# Static Medicine Store Data
MEDICINES = [
    {"id": 1, "name": "Metformin", "description": "Helps control blood sugar levels.", "price": 15.99, "image": "metformin.png"},
    {"id": 2, "name": "Insulin Glargine", "description": "Long-acting insulin for daily management.", "price": 45.50, "image": "insulin.png"},
    {"id": 3, "name": "Glucose Tablets", "description": "Quickly raise low blood sugar levels.", "price": 8.99, "image": "glucose.png"},
    {"id": 4, "name": "Lantus SoloStar", "description": "Pre-filled insulin injection pen.", "price": 120.00, "image": "lantus.png"},
    {"id": 5, "name": "Dapagliflozin", "description": "Removes sugar from the body through urine.", "price": 32.75, "image": "dapagliflozin.png"},
]

class DiabetesInput(BaseModel):
    Pregnancies: float
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: float

@router.get("/", response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@router.get("/predict", response_class=HTMLResponse)
async def predict_page(request: Request):
    return templates.TemplateResponse(request=request, name="predict.html")

@router.get("/store", response_class=HTMLResponse)
async def store_page(request: Request):
    return templates.TemplateResponse(request=request, name="store.html", context={"medicines": MEDICINES})

# --- Authentication Routes ---

@router.get("/admin/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    return templates.TemplateResponse(request=request, name="admin_signup.html")

@router.post("/admin/signup")
async def signup_action(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    try:
        hashed_pw = hash_password(password)
        # First signup is Admin, others are Doctors (simplified logic)
        role = "admin" if db.query(User).count() == 0 else "doctor"
        new_user = User(username=username, email=email, password_hash=hashed_pw, role=role)
        db.add(new_user)
        db.commit()
        return RedirectResponse(url="/admin/login", status_code=303)
    except Exception as e:
        logger.error(f"Signup error: {e}")
        return RedirectResponse(url="/admin/signup?error=exists", status_code=303)

@router.get("/admin/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="admin_login.html")

@router.post("/admin/login")
async def login_action(
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if user and verify_password(password, user.password_hash):
        response = RedirectResponse(url="/admin/dashboard" if user.role == "admin" else "/", status_code=303)
        response.set_cookie(key="session_user", value=user.username)
        return response
    return RedirectResponse(url="/admin/login?error=invalid", status_code=303)

@router.get("/admin/logout")
async def logout(response: Response):
    response = RedirectResponse(url="/admin/login", status_code=303)
    response.delete_cookie("session_user")
    return response

# --- Admin Dashboard & Dedicated Sections (RBAC) ---

@router.get("/admin/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user or current_user.role != "admin":
        return HTMLResponse(content="<h1>Access Denied</h1><p>Admins only.</p>", status_code=403)
    
    total = db.query(Prediction).count()
    high_count = db.query(Prediction).filter(Prediction.prediction == "High").count()
    percentage = f"{(high_count/total*100):.1f}%" if total > 0 else "0.0%"
    
    recent = db.query(Prediction).order_by(Prediction.created_at.desc()).limit(5).all()
    
    stats = {
        "total_predictions": total,
        "high_risk_percentage": percentage,
        "recent_activity": recent
    }
    return templates.TemplateResponse(request=request, name="admin_dashboard.html", context={"stats": stats, "page": "dashboard"})

@router.get("/admin/predictions", response_class=HTMLResponse)
async def admin_predictions(request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user:
        return RedirectResponse(url="/admin/login")
    
    # Doctor can see, Admin can see.
    predictions = db.query(Prediction).order_by(Prediction.created_at.desc()).all()
    return templates.TemplateResponse(request=request, name="admin_dashboard.html", context={"data": predictions, "page": "predictions"})

@router.get("/admin/users", response_class=HTMLResponse)
async def admin_users(request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user or current_user.role != "admin":
        return HTMLResponse(content="<h1>Access Denied</h1>", status_code=403)
    
    users = db.query(User).all()
    return templates.TemplateResponse(request=request, name="admin_dashboard.html", context={"data": users, "page": "users"})

# --- ML Prediction Routes ---

@router.post("/predict_json")
async def predict_json(data: DiabetesInput, db: Session = Depends(get_db)):
    try:
        result = prediction_service.get_prediction_result(data.model_dump())
        # Save to DB
        new_pred = Prediction(
            patient_id=str(uuid.uuid4())[:8],
            glucose=data.Glucose,
            bmi=data.BMI,
            age=int(data.Age),
            prediction=result['risk_level'],
            probability=result['probability']
        )
        db.add(new_pred)
        db.commit()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/predict", response_class=HTMLResponse)
async def predict_form(
    request: Request,
    Pregnancies: float = Form(...),
    Glucose: float = Form(...),
    BloodPressure: float = Form(...),
    SkinThickness: float = Form(...),
    Insulin: float = Form(...),
    BMI: float = Form(...),
    DiabetesPedigreeFunction: float = Form(...),
    Age: float = Form(...),
    db: Session = Depends(get_db)
):
    try:
        input_data = {
            "Pregnancies": Pregnancies, "Glucose": Glucose, "BloodPressure": BloodPressure,
            "SkinThickness": SkinThickness, "Insulin": Insulin, "BMI": BMI,
            "DiabetesPedigreeFunction": DiabetesPedigreeFunction, "Age": Age
        }
        result = prediction_service.get_prediction_result(input_data)
        
        # Save to real database
        new_pred = Prediction(
            patient_id="PAT-" + str(uuid.uuid4())[:6].upper(),
            glucose=Glucose,
            bmi=BMI,
            age=int(Age),
            prediction=result['risk_level'],
            probability=result['probability']
        )
        db.add(new_pred)
        db.commit()
        
        return templates.TemplateResponse(
            request=request, name="result.html", 
            context={"result": result, "input_data": input_data}
        )
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return templates.TemplateResponse(
            request=request, name="predict.html", 
            context={"error": "Model error. Ensure artifacts exist."}
        )
