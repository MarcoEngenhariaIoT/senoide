# Gerador de Sinal Senoidal - Python

Projeto desenvolvido para a disciplina de **Eletrônica Analógica** do curso de **Engenharia de Controle e Automação**, consistindo em um gerador de sinais senoidais via placa de som do computador.

## Objetivo

Gerar um sinal senoidal puro de frequência específica através da saída de áudio do computador, permitindo sua utilização como fonte de sinal para testes em circuitos e amplificadores analógicos.

## Características

- Geração de senoide com frequência configurável
- Alta taxa de amostragem (192 kHz)
- Duração personalizável do sinal
- Interface simples via linha de comando
- Saída em formato de ponto flutuante 32-bit

## Tecnologias Utilizadas

- **Python 3.x**
- **PyAudio** - Interface com a placa de áudio
- **NumPy** - Cálculos numéricos e geração do sinal

## Estrutura do Projeto

```
Gerador-Senoide/
├── senoide.py          # Script principal em Python
├── senoide.bat         # Arquivo batch para execução no Windows
```

## Configuração e Instalação

### Pré-requisitos
- Python 3.x instalado
- Pacotes: PyAudio e NumPy

### Instalação das Dependências
pip install pyaudio numpy
```

## Como Usar

### Execução Rápida (Windows)
1. Execute o arquivo `senoide.bat`
2. O sinal senoidal de 1 kHz será reproduzido por 5 minutos

### Execução Manual
```bash
python senoide.py
```

## Personalização

Edite o arquivo `senoide.py` para modificar os parâmetros:

```python
volume = 1        # Volume (0.0 a 1.0)
fs = 192000       # Frequência de amostragem (Hz)
tempo = 300       # Duração em segundos
fc = 1000         # Frequência do sinal (Hz)
```

### Exemplo: Sinal de 440 Hz por 10 segundos
```python
fs = 44100        # CD quality
tempo = 10        # 10 segundos
fc = 440          # Lá musical
```

## Especificações Técnicas

- **Formato de áudio**: 32-bit float
- **Canais**: Mono
- **Frequências suportadas**: 20 Hz a 20 kHz (faixa audível)
- **Resolução spectral**: Determinada pela frequência de amostragem

## Aplicações

- Teste de amplificadores operacionais
- Análise de resposta em frequência de filtros
- Calibração de equipamentos de medição
- Ensaios em circuitos RLC
- Demonstrações em laboratório de eletrônica

## Limitações e Considerações

1. **Qualidade da placa de som**: A pureza do sinal depende do DAC da placa
2. **Impedância de saída**: Típica de saídas de áudio (32-600 Ω)
3. **Nível de tensão**: Sinal de linha (~1 Vpp)
4. **Acoplamento AC**: A maioria das placas possui capacitor de acoplamento, mas é recomendável colocar um capacitor de 4,7μF na saída da placa de som
5. **Responsabilidade**: Não nos responsabilizamos pelo uso dessa técnica, por conta e risco

## Autor

**Eng. Marco Aurélio Machado**  
*Engenharia de Controle e Automação*

## Licença

Este projeto é de uso educacional. Livre para uso e modificação com atribuição.

---

## Links Úteis

- [Documentação PyAudio](https://people.csail.mit.edu/hubert/pyaudio/)
- [NumPy Reference](https://numpy.org/doc/)
- [Teoria de Amostragem de Sinais](https://en.wikipedia.org/wiki/Nyquist–Shannon_sampling_theorem)

