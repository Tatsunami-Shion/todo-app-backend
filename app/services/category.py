from sqlalchemy.orm import Session

from app.cache.redis import RedisCacheBackend
from app.core.config import get_settings
from app.repositories.category import CategoryRepository
from app.schemas.category import CategoryCreateSchema, CategoryReadSchema

class CategoryNotFound(Exception):
    """Категория не найдена"""

settings = get_settings()

class CategoryService:
    def __init__(self, db: Session):
        self.db = db
        self.category_repository = CategoryRepository(db)
        self.cache = RedisCacheBackend(redis_url=settings.redis_url,cache_ttl_seconds=settings.cache_ttl_seconds)
    
    def list_category(self) -> list[CategoryReadSchema]:
        cached_categories = self.cache.get(settings.cache_category_key)
        if cached_categories is not None:
            return cached_categories
        
        categories_orm = self.category_repository.get_all()
        categories_read = [CategoryReadSchema.model_validate(category) for category in categories_orm]
        categories_for_cache = [category.model_dump() for category in categories_read]
        
        self.cache.set(settings.cache_category_key, categories_for_cache)
        return categories_read
    
    def create_category(self, category_create: CategoryCreateSchema) -> CategoryReadSchema:
        self.cache.delete(settings.cache_category_key)
        
        category_orm = self.category_repository.create(name=category_create.name)
        self.db.commit()
        return CategoryReadSchema.model_validate(category_orm)
    
    def update_category(self, category_id: str, update_category: CategoryCreateSchema) -> CategoryReadSchema:
        self.cache.delete(settings.cache_category_key)
        
        category_orm = self.category_repository.get_by_id(category_id=category_id)
        if not category_orm:
            raise CategoryNotFound("Категория не найдена")
        if update_category.name is not None:
            category_orm.name = update_category.name
        
        self.db.commit()
        return CategoryReadSchema.model_validate(category_orm)
    
    def delete_category(self, category_id: str) -> None:
        self.cache.delete(settings.cache_category_key)
        
        category_for_delete = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_delete:
            raise CategoryNotFound("Категория не найдена")
        self.category_repository.delete(category_for_delete)
        
        self.db.commit()