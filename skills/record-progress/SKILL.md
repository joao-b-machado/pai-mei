---
name: pai-mei-record-progress
description: Registrar progresso validado e produzir evidência de persistência.
---

1. Crie envelope pai-mei/operation com ator, origem e chave de idempotência.
2. Solicite lesson.record ao serviço autorizado.
3. Só informe conclusão após status=success e referência persistida.
4. Em falha, conflito ou ausência de escrita, mantenha a proposta como rascunho não oficial.
