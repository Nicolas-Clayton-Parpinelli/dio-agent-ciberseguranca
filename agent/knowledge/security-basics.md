# Fundamentos de segurança

Base usada pela skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

- **Ativo:** o que tem valor e precisa ser protegido (dados, servidor, serviço, conta).
- **Vulnerabilidade:** uma fraqueza no ativo ou na forma como ele é usado.
- **Ameaça:** quem ou o que pode aproveitar a fraqueza.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que causaria.

Exemplo: uma porta sem tranca é a vulnerabilidade, um invasor é a ameaça, e o risco depende de onde fica a porta e do que há atrás dela.

## Tríade CIA

- **Confidencialidade:** só quem pode ver, vê.
- **Integridade:** o dado não é alterado sem autorização.
- **Disponibilidade:** o serviço funciona quando é preciso.

## Três catálogos que não são a mesma coisa

- **CWE:** tipos de fraqueza (o erro que se comete ao programar ou configurar).
- **CVE:** uma vulnerabilidade específica, em um produto e versão.
- **MITRE ATT&CK:** técnicas que atacantes usam. Descreve o ataque, não a falha.

Fontes oficiais: https://cwe.mitre.org, https://www.cve.org e https://attack.mitre.org.

## Boas práticas

**Código**
- Separar dados de comandos (consultas parametrizadas).
- Validar a entrada no servidor.
- Guardar senhas com hash próprio para senhas (Argon2, bcrypt ou scrypt), nunca em texto puro.
- Deixar chaves e senhas fora do código e do repositório.
- Mostrar erros genéricos para o usuário e registrar o detalhe em log.
- Limitar tentativas de login e usar um segundo fator quando possível.

**Infraestrutura**
- Expor só as portas e os serviços necessários.
- Manter o sistema e as dependências atualizados.
- Dar a cada conta o menor privilégio possível.
- Em acesso remoto por SSH, preferir chave em vez de senha e não entrar direto como root.
- Ter logs, alertas e backup com restauração testada.

**Cuidado ao mudar um servidor remoto:** antes de mexer em firewall ou SSH, garanta outra forma de acesso, para não ficar do lado de fora.
