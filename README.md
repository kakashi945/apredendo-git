## Principais comandos Git

### 1. git init
Cria uma pasta especial chamada repositório git, onde o git começa a controlar as versões dos arquivos. Use este comando apenas uma vez ao começar um projeto.
```bash
git init
```
### 2. git add
Escolhe quais arquivos você quer salvar na próxima versão. "Stage" significa que o arquivo está pronto para ser salvo. Use para preparar arquivos antes de salvar as mudanças.
```bash
git add nome-do-arquivo
# Para preparar todos os arquivos de uma vez:
git add .
```
### 3. git commit
Salva uma nova versão dos arquivos preparados. Sempre escreva uma mensagem explicando o que mudou. Assim, você pode voltar para versões anteriores se precisar.
```bash
git commit -m "Descreva aqui o que mudou"
```
### 4. git status
Mostra uma lista dos arquivos que mudaram, quais estão prontos para serem salvos e quais ainda não estão. Use para conferir o que está acontecendo no projeto.
```bash
git status
```
### 5. git log
Mostra todas as versões salvas (commits) do projeto, com data, autor e mensagem. Ajuda a entender o histórico das mudanças.
```bash
git log --oneline --decorate --graph --all
```
### 6. git branch
Permite criar caminhos diferentes para o projeto, chamados "branches". Útil para testar ideias sem mexer no principal. Também serve para listar todos os branches.
```bash
git branch
# Para criar um novo branch:
git branch nome-do-branch
```
### 7. git checkout
Troca para outro branch, ou recupera arquivos antigos. Use para mudar de versão ou de linha de trabalho.
```bash
git checkout nome-do-branch
```
### 8. git merge
Junta as mudanças feitas em outro branch com o branch atual. Use para combinar trabalhos diferentes.
```bash
git merge nome-do-branch
```
### 9. git remote
Conecta seu projeto local a um projeto guardado na internet (por exemplo, no GitHub). Use para trabalhar em equipe ou guardar seu projeto online.
```bash
git remote add origin url-do-repositorio
```
### 10. git push
Envia suas versões salvas (commits) para o projeto online, para que outras pessoas possam ver ou colaborar.
```bash
git push origin nome-do-branch
```
### 11. git pull
Baixa as últimas mudanças do projeto online para o seu computador, mantendo tudo atualizado.
```bash
git pull origin nome-do-branch
```
### 12. git clone
Copia um repositório remoto para o computador local.
```bash
git clone url-do-repositorio
```

### 13. git fetch
Busca atualizações do repositório remoto sem mesclar.
```bash
git fetch origin
```

### 14. git diff
Mostra as diferenças entre arquivos ou commits.
```bash
git diff
```

### 15. git reset
Desfaz commits ou remove arquivos da área de stage.
```bash
git reset --hard hash-do-commit
```

### 16. git revert
Cria um novo commit que desfaz alterações de um commit anterior.
```bash
git revert hash-do-commit
```

### 17. git stash
Salva temporariamente alterações não commitadas.
```bash
git stash
```

### 18. git tag
Cria ou lista tags (marcadores de versão).
```bash
git tag
git tag nome-da-tag
```

### 19. git config
Configura opções do git (nome, e-mail, editor, etc).
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### 20. git rm
Remove arquivos do repositório e do diretório.
```bash
git rm nome-do-arquivo
```

### 21. git mv
Move ou renomeia arquivos.
```bash
git mv nome-antigo nome-novo
```

### 22. git show
Exibe informações detalhadas sobre objetos do git (commits, tags, etc).
```bash
git show hash-do-commit
```

### 23. git describe
Mostra uma descrição legível de um commit baseado em tags.
```bash
git describe
```

### 24. git shortlog
Resumo dos commits agrupados por autor.
```bash
git shortlog
```

### 25. git blame
Mostra quem modificou cada linha de um arquivo.
```bash
git blame nome-do-arquivo
```

### 26. git cherry-pick
Aplica um commit específico de outro branch ao branch atual.
```bash
git cherry-pick hash-do-commit
```

### 27. git reflog
Exibe o histórico de referências do HEAD e branches.
```bash
git reflog
```

### 28. git archive
Cria um arquivo compactado do projeto.
```bash
git archive --format=zip HEAD -o projeto.zip
```

### 29. git bisect
Ajuda a encontrar o commit que introduziu um bug.
```bash
git bisect start
```

### 30. git clean
Remove arquivos não rastreados do diretório de trabalho.
```bash
git clean -f
```

### 31. git grep
Procura por padrões de texto nos arquivos do repositório.
```bash
git grep "texto"
```

### 32. git rebase
Reaplica commits em cima de outro branch.
```bash
git rebase nome-do-branch
```

### 33. git submodule
Gerencia repositórios dentro de outros repositórios.
```bash
git submodule add url-do-repositorio caminho
```

# Guia rápido de comandos Git

## O que é Git?
Git é um sistema de controle de versão distribuído, usado para gerenciar e versionar projetos de software.

## Principais comandos Git

### 1. git init
Inicia um novo repositório Git na pasta atual.
```bash
git init
```

### 2. git add
Adiciona arquivos à área de stage (preparação para commit).
```bash
git add nome-do-arquivo
# ou para adicionar todos os arquivos
git add .
```

### 3. git commit
Registra as alterações adicionadas no repositório.
```bash
git commit -m "mensagem do commit"
```

### 4. git status
Mostra o estado atual dos arquivos (modificados, em stage, etc).
```bash
git status
```

### 5. git log
Exibe o histórico de commits do repositório.

```bash
git log --oneline --decorate --graph --all
```

#### git remote 
- comando para associar o repositorio local com o remoto.

~~~ bash 
git git remote add origin https://github.com/usuario/repositorio 
~~~

git commit -m "adicionando na forma remota"

#### git push 
- Comando para puchar todos os arquivos para a nuvem 
~~~ bash 
git push -u origin main 
~~~
