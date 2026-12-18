# Conceitos de Segurança da Informação

## Vulnerabilidade, ameaça e risco

- Vulnerabilidade: É uma falha, fraqueza ou brecha no desenvolvimento, configuração ou execução de um sistema, software ou rede. Exemplo: Um computador que está com o sistema operacional desatualizado ou com uma porta de rede desnecessariamente aberta e exposta.

- Ameaça: É qualquer elemento, agente externo ou evento malicioso (como um hacker, malware ou desastre) que possui o potencial de explorar uma vulnerabilidade para causar danos. Exemplo: Um cibercriminoso enviando um e-mail de *phishing* para tentar roubar senhas de funcionários.

- Risco: É a probabilidade de uma ameaça conseguir explorar uma vulnerabilidade existente, combinada com a estimativa do impacto e da perda que essa invasão causará ao sistema ou à organização. Exemplo: A chance real de uma empresa sofrer um vazamento de dados confidenciais e prejuízo financeiro porque mantinha um software vulnerável acessível na internet sem atualização.

Em resumo, a **vulnerabilidade** é a falha ou fraqueza existente no sistema, a **ameaça** é o agente ou evento com potencial de explorá-la, e o **risco** é a probabilidade e o impacto de essa exploração se concretizar.

## Tríade CIA

- Confidencialidade: Garantia de que a informação só estará acessível a pessoas, sistemas ou processos devidamente autorizados, impedindo a leitura ou o vazamento de dados por terceiros não autorizados. Exemplo: O uso de criptografia e senhas para proteger os dados bancários de um cliente enquanto ele navega no aplicativo.

- Integridade: Garantia de que a informação permanece exata, completa e autêntica, protegida contra qualquer alteração, exclusão ou adulteração não autorizada ou acidental. Exemplo: O uso de um código de verificação (*hash*) para confirmar que um arquivo baixado da internet não foi modificado nem infectado durante o download.

- Disponibilidade: Garantia de que os sistemas, redes e dados estejam acessíveis e funcionando perfeitamente sempre que os usuários autorizados precisarem utilizá-los. Exemplo: * O uso de servidores redundantes e mecanismos de defesa contra ataques DDoS para evitar que o site de uma loja fique fora do ar.

## Boas práticas de segurança

1. Princípio do menor privilégio
2. Defesa em profundidade
3. Não confiar em entrada do usuário
4. Manter dependências atualizadas
5. Logar eventos de segurança
