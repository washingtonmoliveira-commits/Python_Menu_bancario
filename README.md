Sistema Menu Bancário Simples em Python

Sobre o Projeto
Este projeto é uma simulação de um sistema bancário básico que opera via terminal (CLI - Command Line Interface). Foi desenvolvido como um exercício para praticar conceitos fundamentais de programação em Python, incluindo manipulação de variáveis, estruturas de decisão, laços de repetição e funções.

O sistema permite que um único usuário realize três operações essenciais: depósito, saque e visualização de extrato, seguindo regras de negócio específicas.

#Funcionalidades#
O sistema implementa as seguintes operações:

[1] Depositar: Adicionar valores à conta.

[2] Sacar: Retirar valores da conta.

[3] Extrato: Visualizar o histórico de transações e o saldo atual.

[0] Sair: Encerrar a aplicação.

Regras de Negócio

#Operação de Depósito#
O sistema deve permitir apenas o depósito de valores positivos.

Todos os depósitos são registrados e exibidos na operação de extrato.

#Operação de Saque#
O sistema permite um máximo de 3 saques diários.

O valor limite por saque é de R$ 1.000,00.

Caso o saldo em conta seja insuficiente, o sistema não autorizará o saque.

Todos os saques são registrados e exibidos na operação de extrato.

#Operação de Extrato#
Deve listar todas as transações de depósito e saque realizadas.

Ao final da listagem, deve exibir o saldo atual da conta.

Os valores devem ser formatados no padrão monetário brasileiro, por exemplo: R$ 1500.45.

#Tecnologias Utilizadas#
O projeto foi desenvolvido inteiramente com:

Python 3

#Alterações e melhorias realizadas#

Foram alterados parâmetros e realizadas melhorias como mensagem de boas vindas e agradecimento ao finalizar as operações.
