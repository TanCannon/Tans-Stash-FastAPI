from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List
from src.models.post_model import PostStatus

### Base → Create → Response pattern ###
class PostBase(BaseModel):
    
    title: str = Field(..., max_length=255) #In Pydantic, ... is called the Ellipsis object. When used as the default value in Field(), it tells Pydantic: “There is no default value. The user must provide this field.”
    slug: str = Field(..., max_length=255, pattern="^[a-z0-9-]+$")
    status: PostStatus = Field(default=PostStatus.DRAFT)
    content: str
    tag_line: str = Field(..., max_length=255)
    description: Optional[str] = Field(
        default="Tan's Stash",
        max_length=500
    )
    img_file: Optional[str] = Field(
        default=None,
        max_length=500
    )


class PostCreate(PostBase):
    pass


class PostResponse(PostBase):
    sno: int
    date: datetime
    last_modified: Optional[datetime] = None
    toc: Optional[list] = None

    model_config = ConfigDict(from_attributes=True)

# for pagination of the posts
class PaginatedPosts(BaseModel):
    items: List[PostResponse]
    total: int
    skip: int
    limit: int
