from dataclasses import dataclass

from awspa.output.document_packer.models import (
    PackingResult,
)
from awspa.validator.models import (
    ValidationResult,
)


@dataclass(slots=True)
class OutputResult:
    """
    Resultado final do OutputPipeline.
    """

    #
    # Documento IAM otimizado.
    #
    policy: dict

    #
    # Alias mantido por compatibilidade.
    #
    document: dict

    #
    # Resultado do empacotamento.
    #
    packed_documents: PackingResult | None = None

    #
    # Resultado da validação.
    #
    validation: ValidationResult | None = None
