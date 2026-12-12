# Segurança operacional

- Vincule o serviço a 127.0.0.1 por padrão; exponha rede somente atrás de TLS.
- Configure PAI_MEI_TOKENS por secret manager ou ambiente, nunca em arquivos versionados. Formato: JSON token -> lista de papéis read, teach, assessment ou admin.
- Separe tokens por integração e conceda o menor privilégio.
- Restrinja permissões do diretório de dados e inclua audit/ e backups na política de retenção.

## Limites desta implementação

O armazenamento usa gravação atômica e auditoria append-only, mas o lock é por processo. Não execute múltiplas instâncias no mesmo diretório. Backup automático, recuperação point-in-time, rotação de auditoria, locks distribuídos e autenticação externa ainda exigem implementação antes de produção multiusuário. O token bearer inicial deve ser substituído por gestão de identidade/segredos adequada em implantação pública.
