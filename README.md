# NetMonitor

![Python](https://img.shields.io/badge/Python-3.14+-3776AB?logo=python&logoColor=white)

Aplicativo desktop em Python para monitorar status da rede de forma simples. O projeto mostra informações básicas da conexão, mede o ping, faz teste de velocidade e exibe um gráfico com o histórico recente do ping.

## Funcionalidades

- Consulta o IP público e dados de localização aproximada.
- Verifica se a internet está online.
- Mede o ping em milissegundos.
- Executa teste de download e upload.
- Mostra um gráfico com as últimas medições de ping.

## Tecnologias usadas

- Python
- Tkinter
- Matplotlib
- requests
- ping3
- speedtest-cli

## Como executar

1. Crie e ative o ambiente virtual do projeto, se ainda não existir.
2. Instale as dependências:

```bash
pip install requests ping3 speedtest-cli matplotlib
```

3. Inicie a aplicação:

```bash
python main.py
```

## Estrutura do projeto

- `main.py` - ponto de entrada da aplicação e atualização periódica da interface.
- `ui.py` - interface gráfica com os widgets, gráfico e layout.
- `network.py` - funções de rede para IP, ping, status online e velocidade.

## Observações

- O teste de velocidade pode falhar dependendo da rede ou de bloqueios do serviço Speedtest.
- A pasta `__pycache__` e o ambiente virtual `.venv` são ignorados pelo Git.

## Licença

Projeto de estudo, sem licença definida até o momento.

