from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.serie import SerieModel
from app.schema.serie import SerieSchema


serie = APIRouter()

@serie.post("/")
async def criar_serie(dados: SerieSchema, db: Session = Depends(get_db)):
    nova_serie = SerieModel(**dados.model_dump())
    db.add(nova_serie)
    db.commit()
    db.refresh(nova_serie)
    return nova_serie

@serie.get("/series")
async def listar_series(db: Session = Depends(get_db)):
    return db.query(SerieModel).all()


@serie.put("/update/{serie_id}")
async def atualizar_serie(serie_id: int, dados: SerieSchema, db: Session = Depends(get_db)):
    # 1. Busca o registro no banco
    serie_api = db.query(SerieModel).filter(SerieModel.id == serie_id).first()

    # 2. Verifica se a série existe
    if not serie_api:
        raise HTTPException(status_code=404, detail="Série não encontrada")

    # 3. Atualiza os campos dinamicamente
    # O .dict() (ou .model_dump() no Pydantic v2) transforma o schema em dicionário
    update_data = dados.dict(exclude_unset=True)
    
    for chave, valor in update_data.items():
        setattr(serie_api, chave, valor)

    # 4. Salva as alterações
    db.add(serie_api)
    db.commit()
    db.refresh(serie_api) # Atualiza o objeto com o que foi salvo

    return {"message": "Série atualizada com sucesso", "serie": serie_api}


@serie.delete("/delete/{serie_id}")
async def deletar_serie(serie_id: int, db: Session = Depends(get_db)):
    # 1. Busca no banco
    serie_api = db.query(SerieModel).filter(SerieModel.id == serie_id).first()

    # 2. Validação simples
    if not serie_api:
        raise HTTPException(status_code=404, detail="Série não encontrada")

    # 3. Deleta e salva
    db.delete(serie_api)
    db.commit()

    return {"message": "Série removida com sucesso"}












































































































































































































































