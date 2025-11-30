from fastapi import FastAPI
from routers import plantas, plantas_sembradas, tipos_cuidado, tipos_sembrado, estados, usuarios, codigos_tokens

import utils.transport
import utils.session
app = FastAPI()

app.include_router(plantas.router, prefix="/plants", tags=["Plants"])
app.include_router(plantas_sembradas.router, prefix="/planted_plants", tags=["Planted Plants"])
app.include_router(tipos_cuidado.router, prefix="/care_types", tags=["Care Types"])
app.include_router(tipos_sembrado.router, prefix="/planting_types", tags=["Planting Types"])
app.include_router(estados.router, prefix="/statuses", tags=["Statuses"])
app.include_router(usuarios.router, prefix="/users", tags=["Users"])
app.include_router(codigos_tokens.router, prefix="/codigos_tokens", tags=["Codigos Tokens"])

