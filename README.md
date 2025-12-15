<div align="center">

# 🖱️ Auto Clicker Pro + Macro Recorder

### Automação Profissional para Windows com Interface Moderna

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)
[![Version](https://img.shields.io/badge/Version-2.0-orange.svg)](https://github.com/olverclock/AutoClickerPro/releases)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)](https://github.com/olverclock/AutoClickerPro)

**Desenvolvido por [olverclock](https://github.com/olverclock) © 2024**

[Funcionalidades](#-funcionalidades) • 
[Instalação](#-instalação) • 
[Uso](#-como-usar) • 
[Documentação](#-documentação) • 
[Contribuir](#-contribuindo)

</div>

---

## 📸 Screenshots

<div align="center">

<img width="728" height="653" alt="image" src="https://github.com/user-attachments/assets/447dea58-2398-4d03-bf08-4867944da0a3" />


</div>

---

## ✨ Funcionalidades

### 🖱️ **Auto Clicker Avançado**
- ⚡ **Velocidade Personalizável**: 0.01s até 2.0s entre cliques
- 🎲 **Intervalo Aleatório**: Variação de ±30% para simular comportamento humano
- 🎯 **Tipos de Clique**: Esquerdo, Direito ou Duplo
- 📍 **Posição Fixa**: Clique em coordenadas específicas ou seguir cursor
- 🔢 **Limite de Cliques**: Defina quantidade exata ou ilimitado
- ⏱️ **Contador em Tempo Real**: Monitore cliques e tempo ativo
- ⌨️ **Hotkey Global**: F3 para iniciar/parar (funciona mesmo minimizado)

### 🎬 **Macro Recorder Profissional**
- 🔴 **Gravação Completa**: Captura todos os movimentos do mouse e pressionamentos de tecla
- ⏱️ **Tempo Máximo**: Até 300 segundos de gravação
- 🔁 **Loops Inteligentes**: Reprodução única, N vezes ou infinita (∞)
- ▶️ **Auto-reprodução**: Inicia automaticamente após gravar
- 🗕 **Minimização Automática**: Oculta janela durante gravação/reprodução
- 💾 **Salvar/Carregar**: Armazene suas macros para uso futuro
- ⌨️ **Hotkeys Globais**: F3 (gravar/parar) | F4 (play/stop toggle)
- 📊 **Estatísticas Detalhadas**: Visualize eventos e duração da macro

### 🎨 **Interface Moderna**
- 🌑 **Tema Dark Professional**: Design minimalista e elegante
- 📱 **Responsiva**: Interface compacta e organizada
- 🔄 **Modo Dual**: Alterne facilmente entre Auto Clicker e Macro Recorder
- 📈 **Métricas em Tempo Real**: Visualize estatísticas instantaneamente
- ℹ️ **About Dialog**: Informações do desenvolvedor com um clique

---
## 🚀 Instalação

### **Pré-requisitos**

- Windows 7/8/10/11 (64-bit)
- Python 3.8 ou superior
- Permissões de Administrador (para hotkeys globais)

### **Método 1: Instalação Rápida (Recomendado)**

Clone o repositório
git clone https://github.com/olverclock/AutoClickerPro.git
cd autoclicker-pro

Execute o instalador
install.bat

text

### **Método 2: Instalação Manual**

Instale as dependências
pip install -r requirements.txt

Execute o programa
python pointclick.py

text

---

## 🎯 Como Usar

### **Iniciando o Programa**

1. **Execute como Administrador** (obrigatório para hotkeys)
2. Escolha entre **Auto Clicker** ou **Macro Recorder**
3. Configure as opções desejadas
4. Use as hotkeys para controlar

### **Auto Clicker**

1. Ajuste a velocidade (slider)
2. Selecione o tipo de clique
3. (Opcional) Defina posição fixa
4. (Opcional) Configure limite de cliques
5. Pressione F3 para iniciar/parar

### **Macro Recorder**

1. Configure tempo máximo de gravação
2. Ative opções desejadas (loop, minimização)
3. Pressione F3 para iniciar gravação
4. Execute as ações desejadas
5. Pressione F3 novamente para parar
6. Pressione F4 para reproduzir/parar
7. (Opcional) Salve a macro para uso futuro

---

## ⌨️ Atalhos de Teclado

| Tecla | Auto Clicker | Macro Recorder |
|:-----:|:------------:|:--------------:|
| **F3** | ▶️ Iniciar/Parar Cliques | 🔴 Iniciar/Parar Gravação |
| **F4** | ❌ Não utilizado | ▶️⏹️ Play/Stop (Toggle) |

> 💡 **Dica**: As hotkeys funcionam **globalmente**, mesmo com a janela minimizada ou outro programa em foco!

---

## 🛠️ Tecnologias

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-FF6F00?style=for-the-badge&logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)

</div>

- **Python 3.8+**: Linguagem principal
- **Tkinter**: Interface gráfica (GUI)
- **pynput**: Controle de mouse e teclado
- **keyboard**: Hotkeys globais
- **threading**: Processamento paralelo
- **json**: Armazenamento de configurações

---

## 🤝 Contribuindo

Contribuições são **bem-vindas**! Siga os passos:

1. **Fork** o projeto
2. Crie uma **branch** para sua feature (`git checkout -b feature/MinhaFeature`)
3. **Commit** suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. **Push** para a branch (`git push origin feature/MinhaFeature`)
5. Abra um **Pull Request**

### **Diretrizes**

- ✅ Código limpo e comentado
- ✅ Testes funcionais
- ✅ Documentação atualizada
- ✅ Commits descritivos

---

## 🐛 Reportar Bugs

Encontrou um bug? Abra uma [Issue](https://github.com/olverclock/AutoClickerPro/issues) com:

- 📝 Descrição detalhada do problema
- 🔄 Passos para reproduzir
- 💻 Sistema operacional e versão do Python
- 📋 Log (`autoclicker.log`)

---

## ⚠️ Disclaimer

Este software é fornecido **"como está"** para fins educacionais e de produtividade. 

- ✅ **Uso Permitido**: Testes, automação de tarefas pessoais, desenvolvimento
- ❌ **Uso Proibido**: Trapacear em jogos, violar ToS, atividades maliciosas

**Use com responsabilidade**. O desenvolvedor **não se responsabiliza** por uso indevido.

---

## 📄 Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

MIT License

Copyright (c) 2024 olverclock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...

text

---

## 👨‍💻 Autor

<div align="center">

### **olverclock**

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/olverclock)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:olverhost@olverhost.com.br)

Desenvolvedor apaixonado por automação e ferramentas de produtividade.

</div>

---

## ⭐ Suporte

Se este projeto foi útil para você, considere:

- ⭐ **Star** no GitHub
- 🍴 **Fork** para seus projetos
- 📢 **Compartilhar** com amigos
- 🐛 **Reportar bugs** para melhorias
- 💡 **Sugerir features** via Issues

---

## 📊 Estatísticas

<div align="center">

![GitHub stars](https://img.shields.io/github/stars/olverclock/AutoClickerPro?style=social)
![GitHub forks](https://img.shields.io/github/forks/olverclock/AutoClickerPro?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/olverclock/AutoClickerPro?style=social)

</div>

---

## 📝 Changelog

### **v2.0.0** (Dezembro 2024)

- ✨ Adicionado Macro Recorder completo
- ✨ Hotkeys globais (F3/F4)
- ✨ Loop infinito para macros
- ✨ Minimização automática
- ✨ Interface dark moderna
- ✨ About dialog
- 🐛 Correção de bugs de hotkeys
- 🎨 UI otimizada e reorganizada

### **v1.0.0** (Inicial)

- ✨ Auto Clicker básico
- ✨ Configurações personalizáveis
- ✨ Interface Tkinter

---

## 🔮 Roadmap

- [ ] 🌐 Suporte multi-idiomas
- [ ] 🎨 Temas personalizáveis
- [ ] 📊 Dashboard com estatísticas avançadas
- [ ] 🔌 Sistema de plugins
- [ ] 🌍 Versão Linux/Mac
- [ ] 🤖 IA para otimização de macros
- [ ] ☁️ Sincronização em nuvem

---

<div align="center">

### Feito com ❤️ por [olverclock](https://github.com/olverclock)

**Auto Clicker Pro + Macro Recorder v2.0** © 2024

[⬆ Voltar ao Topo](#-auto-clicker-pro--macro-recorder)

</div>
