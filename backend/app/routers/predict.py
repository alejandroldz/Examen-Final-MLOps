"""POST /predict: riesgo de baja de un socio (requiere API key)."""

from fastapi import APIRouter, Depends
from gimnasio.modelo import cargar_modelo, predecir
from gimnasio.schemas import PrediccionSalida, SocioEntrada

from app.security import verificar_api_key

router = APIRouter(tags=["prediccion"], dependencies=[Depends(verificar_api_key)])


@router.post(
    "/predict",
    summary="Predecir riesgo de baja",
    responses={401: {"description": "API key incorrecta o ausente"}},
)
def predict(entrada: SocioEntrada) -> PrediccionSalida:
    payload = cargar_modelo()
    pred = predecir(entrada, payload)
    return pred
