from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, utils
from ..database import get_db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    
    # 1. Check for duplicates (Senior Devs always validate unique constraints early)
    # Note: We rely on the DB constraint, but handling it here gives a cleaner error message.
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    # 2. Hash the password
    hashed_pwd = utils.hash(user.password)
    user.password = hashed_pwd

    # 3. Create the ORM Model
    new_user = models.User(**user.model_dump())

    # 4. Commit to DB
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # 5. Return
    # We return the whole user (including password), but FastAPI 
    # uses 'response_model=schemas.UserOut' to filter it automatically.
    return new_user