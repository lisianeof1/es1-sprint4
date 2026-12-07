from dataclasses import dataclass, field
from typing import List, Optional

from .material import Material
from .vaga import Vaga


@dataclass
class DadosEstande:
    """«DTO» DadosEstande: dados do estande virtual."""

    logotipo: Optional[str] = None                          # + logotipo : String
    video_url: Optional[str] = None                         # + videoUrl : String
    vagas: List[Vaga] = field(default_factory=list)         # + vagas : List<Vaga>
    materiais: List[Material] = field(default_factory=list)  # + materiais : List<Material>
