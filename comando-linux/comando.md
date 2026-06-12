# git
### ver o status
-   git status

### adicionar arquivos para o commit
-   git add arquivo.txt

### criar o commit com mensagem
-   git commit -m "Corrigido bug na função X"

### Lista os commits pendentes
-   git log origin/main..HEAD


### enviar para o repositório remoto
-   git push origin main

### pegar do repositorio
-   git pull

---
<br>

# SSH 

### `Oque pode Compartilhar ?`
-   chave publica 
-   Identificada com `.pub`
-   senha (passphrase)
- prints, copias ou partes da chave

### `Oque NÂO pode Compartilhar ?`
-   chave privada
-   senha (passphrase)
- prints, copias ou partes da chave

### Testa a conexão
-    ssh -T git@github.com

### Lista ssh no pc 
- ls -al ~/.ssh

### Inicie o ssh-agent:
-   eval "$(ssh-agent -s)"

### Adicione sua chave ao ssh-agent:
-   ssh-add ~/.ssh/id_xxxx

Ele vai pedir a senha uma vez, e depois não pede mais enquanto a sessão estiver aberta.

Assim que o pc desliga e ligar novamente, vai ter que colcar denovo a ssh.



---
<br>

# Doker
### Verificar estatus
-   systemctl status docker.service


### Iniciar
-   sudo systemctl start docker.socket
-   sudo systemctl start docker.service


### Parar
-   sudo systemctl stop docker.service
-   sudo systemctl stop docker.socket
