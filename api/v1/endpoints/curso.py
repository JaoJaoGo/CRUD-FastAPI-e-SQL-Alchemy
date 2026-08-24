from typing import List
from fastapi import APIRouter, status, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from models.curso_model import CursoModel
from schemas.curso_schema import CursoSchema
from core.deps import get_session

router = APIRouter()

# POST curso
@router.post('/', status_code=status.HTTP_201_CREATED, response_model=CursoSchema)
async def post_curso(curso: CursoSchema, db: AsyncSession = Depends(get_session)):
    novo_curso = CursoModel(titulo=curso.titulo, aulas=curso.aulas, horas=curso.horas)

    db.add(novo_curso)
    await db.commit()

    return novo_curso

# GET cursos
@router.get('/', response_model=List[CursoSchema])
async def get_cursos(db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel)
        result = await session.execute(query)
        cursos: List[CursoModel] = result.scalars().all()

        return cursos

# GET curso por id
@router.get('/{id}', response_model=CursoSchema, status_code=status.HTTP_200_OK)
async def get_curso(id: int, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == id)
        result = await session.execute(query)
        curso: CursoModel = result.scalar_one_or_none()

        if not curso:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Curso não encontrado com id {id}")
        
        return curso

# PUT curso
@router.put('/{id}', response_model=CursoSchema, status_code=status.HTTP_202_ACCEPTED)
async def put_curso(id: int, curso: CursoSchema, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == id)
        result = await session.execute(query)
        curso_up: CursoModel = result.scalar_one_or_none()

        if not curso_up:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Curso não encontrado com id {id}")
        
        curso_up.titulo = curso.titulo
        curso_up.aulas = curso.aulas
        curso_up.horas = curso.horas

        await session.commit()

        return curso_up

# DELETE curso
@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_curso(id: int, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == id)
        result = await session.execute(query)
        curso_del: CursoModel = result.scalar_one_or_none()
        
        if not curso_del:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Curso não encontrado com id {id}")
        
        await session.delete(curso_del)
        await session.commit()

        return Response(status_code=status.HTTP_204_NO_CONTENT)