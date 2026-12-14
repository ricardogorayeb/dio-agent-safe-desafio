# Fundamentos de Cibersegurança

## Conceitos fundamentais

- **Vulnerabilidade:** É uma fraqueza ou falha no sistema (ex.: senha fraca ou software desatualizado).
- **Ameaça:** É o agente ou evento capaz de explorar essa fraqueza (ex.: um atacante ou um malware).
- **Risco:** É a probabilidade de a ameaça explorar a vulnerabilidade somada ao impacto que isso causará (ex.: chance de ter os dados roubados e o prejuízo disso).

## Tríade CID (CIA Triad)

- **Confidencialidade:** Garante que a informação seja acessada apenas por quem tem permissão (ex.: criptografia e controle de acesso).
- **Integridade:** Garante que a informação seja exata, completa e não alterada de forma indevida (ex.: hashes e assinaturas digitais).
- **Disponibilidade:** Garante que a informação e os sistemas estejam acessíveis quando necessários (ex.: backups e redundância).

## Avaliação de risco (Impacto, Probabilidade e Severidade)

Para estimar a severidade (ou nível de risco), cruza-se a probabilidade de o evento acontecer com o impacto caso aconteça.

### 1. Matriz de risco

Classifica-se cada eixo em níveis (Baixo, Médio, Alto) e lê-se o cruzamento:

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Alta**                | Médio | Alto  | Crítico |
| **Média**               | Baixo | Médio | Alto |
| **Baixa**               | Baixo | Baixo | Médio |

- **Como definir a probabilidade:** Frequência histórica, exposição externa, facilidade de exploração e controles existentes.
- **Como definir o impacto:** Prejuízo financeiro, parada operacional, multa/legal, dano à reputação e quebra de confidencialidade, integridade ou disponibilidade (CID).

### 2. Regra prática de decisão

- **Crítico / Alto:** Exige ação imediata, correção prioritária e monitoramento próximo.
- **Médio:** Planejar correção em prazo definido e aplicar mitigação temporária se necessário.
- **Baixo:** Aceitar o risco formalmente ou tratar em rotina normal, se o custo da correção for maior que o dano potencial.

## Boas práticas defensivas

Para reduzir a probabilidade de falhas exploráveis e erros de segurança no dia a dia:

- **Gestão de Patches e Atualizações:** Aplicar correções de segurança regularmente em sistemas operacionais, servidores, bibliotecas e aplicativos, fechando brechas conhecidas antes que sejam exploradas.
- **Princípio do Menor Privilégio (PoLP):** Conceder a usuários, contas e sistemas apenas as permissões estritamente necessárias para suas funções, limitando o alcance de um erro humano ou comprometimento de conta.
- **Validação de Entrada e Revisão de Código:** Validar todos os dados recebidos de fontes externas e realizar revisões de código ou testes automatizados (como SAST/DAST) antes do deploy para evitar falhas lógicas e injeções comuns.


