from fastapi import APIRouter, status, Depends
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio.session import AsyncSession
from .service import BookService
from src.db.main import get_session
from .schema import BookModel, BookCreateModel, BookupdateModel
from typing import List
from .models import Book


book_router = APIRouter()
book_service = BookService()


@book_router.get("/", status_code=status.HTTP_200_OK, response_model=list[Book])
async def getBooks(session: AsyncSession = Depends(get_session)):
    books = await book_service.get_all_books(session)
    return books


@book_router.get("/{book_id}", status_code=status.HTTP_200_OK, response_model=Book)
async def getBook(book_id: str, session: AsyncSession = Depends(get_session)):
    book = await book_service.get_book(book_id, session)
    if book:
        return book
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


@book_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Book)
async def createBook(book_data: BookCreateModel, session: AsyncSession = Depends(get_session)):
    book = await book_service.create_book(book_data, session)
    return book


@book_router.patch("/{book_id}", status_code=status.HTTP_202_ACCEPTED, response_model=Book)
async def updateBook(book_id: str, book_data: BookupdateModel, session: AsyncSession = Depends(get_session)):
    book = await book_service.update_book(
        uid=book_id, book_data=book_data, session=session)
    if book:
        return book
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
@book_router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deleteBook(book_id:str, session: AsyncSession = Depends(get_session)) -> None:
    book = await book_service.delete_book(uid=book_id, session=session)
    if book:
        return None
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
