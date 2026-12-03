from fastapi import APIRouter, Depends, HTTPException,status

from app.api.dependencies import get_category_service
from app.schemas.category import CategoryCreateSchema, CategoryReadSchema
from app.services.category import CategoryNotFound, CategoryService


router1 = APIRouter(prefix="/categories")


@router1.get("")
def read_categories(category_service: CategoryService = Depends(get_category_service)) -> list[CategoryReadSchema]:
    return category_service.list_category()


@router1.post("",status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreateSchema, category_service: CategoryService = Depends(get_category_service)) -> CategoryReadSchema:
    return category_service.create_category(payload)

@router1.patch("/{category_id}")
def update_category(category_id: str, payload: CategoryCreateSchema, category_service: CategoryService = Depends(get_category_service)) -> CategoryReadSchema:
    try:
        return category_service.update_category(category_id=category_id,update_category=payload)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router1.delete("/{category_id}",status_code=status.HTTP_204_NO_CONTENT) 
def delete_category(category_id: str, category_service: CategoryService = Depends(get_category_service)) -> None:
    try:
        category_service.delete_category(category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)