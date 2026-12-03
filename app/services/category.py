from sqlalchemy.orm import Session

from app.repositories.category import CategoryRepository
from app.schemas.category import CategoryCreateSchema, CategoryReadSchema

class CategoryNotFound(Exception):
    """Категория не найдена"""


class CategoryService:
    def __init__(self, db: Session):
        self.db = db
        self.category_repository = CategoryRepository(db)
    
    def list_category(self) -> list[CategoryReadSchema]:
        categories_orm = self.category_repository.get_all()
        return [CategoryReadSchema.model_validate(category) for category in categories_orm]
    
    def create_category(self, category_create: CategoryCreateSchema) -> CategoryReadSchema:
        category_orm = self.category_repository.create(name=category_create.name)
        self.db.commit()
        return CategoryReadSchema.model_validate(category_orm)
    
    def update_category(self, category_id: str, update_category: CategoryCreateSchema) -> CategoryReadSchema:
        category_orm = self.category_repository.get_by_id(category_id=category_id)
        if not category_orm:
            raise CategoryNotFound("Категория не найдена")
        if update_category.name is not None:
            category_orm.name = update_category.name
        
        self.db.commit()
        return CategoryReadSchema.model_validate(category_orm)
    
    def delete_category(self, category_id: str) -> None:
        category_for_delete = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_delete:
            raise CategoryNotFound("Категория не найдена")
        self.category_repository.delete(category_for_delete)
        
        self.db.commit()