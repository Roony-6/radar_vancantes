from pydantic import BaseModel, Field
from typing import Literal

class VacanteExtraida(BaseModel):
    evidencia: list[str] = Field(
        min_length=1,
        description="De 1 a 3 frases copiadas literalmente de la vacante que justifican las respuestas",
    )
    sub_rol: Literal["AI_ENGINEER", "ML_ENGINEER", "DATA_SCIENTIST", "DATA_ENGINEER", "DATA_ANALYST", "OTRO"] = Field(
        description="Rol según el trabajo principal, no según las herramientas que menciona"
    )
    nivel_ingles: Literal["NO_REQUERIDO", "BASICO", "INTERMEDIO", "AVANZADO", "NO_ESPECIFICADO"] = Field(
        description="Nivel exigido. Si es un rango, el más bajo. Si solo es deseable, NO_REQUERIDO"
    )
    acepta_sin_experiencia: Literal["SI", "NO", "NO_ESPECIFICADO"] = Field(
        description="SI solo si el texto acepta candidatos sin experiencia laboral"
    )
    skills_obligatorios: list[str] = Field(
        description="Tecnologías que el texto exige, aunque estén en otra sección"
    )
    skills_deseables: list[str] = Field(
        description="Tecnologías que el texto menciona como opcionales o valoradas"
    )