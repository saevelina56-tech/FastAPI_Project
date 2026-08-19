from fastapi import FastAPI, Depends, HTTPException, status
from models import AccountCreate, AccountLogin, AccountOut
from storage import find_account_by_username, create_account
from auth import (
    create_access_token,
    authenticate_user,
    get_current_user,
    get_current_admin_user,
    verify_password
)

app = FastAPI(
    title="Auth API",
    description="REST API с JWT аутентификацией и ролевой моделью",
)


@app.post("/register", response_model=AccountOut, status_code=status.HTTP_201_CREATED)
async def register(account: AccountCreate):
    if find_account_by_username(account.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким именем уже существует"
        )
    
    new_account = create_account(
        username=account.username,
        password=account.password,
        role=account.role,
        email=account.email
    )
    
    return AccountOut(
        username=new_account.username,
        role=new_account.role,
        email=new_account.email
    )

@app.post("/login")
async def login(login_data: AccountLogin):
    user = authenticate_user(login_data.username, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.username, "role": user.role})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "username": user.username,
        "role": user.role
    }

@app.get("/me", response_model=AccountOut)
async def get_me(current_user: AccountOut = Depends(get_current_user)):
    return current_user

@app.get("/admin/stats")
async def admin_stats(current_user: AccountOut = Depends(get_current_admin_user)):
    from storage import get_all_accounts
    
    accounts = get_all_accounts()
    return {
        "total_users": len(accounts),
        "users": [
            {
                "username": acc.username,
                "role": acc.role,
                "email": acc.email
            }
            for acc in accounts
        ]
    }


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    if exc.status_code == 401:
        return {
            "error": "Unauthorized",
            "detail": exc.detail
        }
    if exc.status_code == 403:
        return {
            "error": "Forbidden",
            "detail": exc.detail
        }
    return {
        "error": "Error",
        "detail": exc.detail
    }