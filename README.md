# MiBolsillo - Proyecto GitHub CampusLands

Programa en Python de consola para registrar gastos, listarlos y ver el total gastado.

## Integrantes

- Estudiante A (Integrador): Carlos Daniel Arauz Sanjuan
- Estudiante B (Colaborador): Diego Mauricio Wilches Rojas

## Ejecución

python3 main.py
## Bitacora cronologica

La bitácora registra el flujo de trabajo con Git y GitHub. Las capturas identificadas con A corresponden a Carlos Daniel Arauz Sanjuan y las identificadas con B a Diego Mauricio Wilches Rojas. Los nombres de las imágenes se conservan tal como están en `CAPTURAS/`.

### 1. Configuración de Git

#### Hito 1. Comprobar herramientas e identidad (Estudiante A)

Carpeta: inicio y configuración global de Mac. Rama/terminal: no aplica todavía; terminal de Mac.

Comandos:

| Comando | Para qué se usó |
|---|---|
| `git --version` | comprueba la versión de Git |
| `python3 --version` | comprueba la versión de Python |
| `git config --global user.name` | consulta el nombre global de autor |
| `git config --global user.email` | consulta el correo global de autor |
| `git config --global init.defaultBranch` | consulta la rama inicial predeterminada |
| `git config --global --list` | muestra la configuración global activa |

![Versiones de Git y Python](CAPTURAS/A-01-versiones-git-python.png)
![Identidad Git de Carlos](CAPTURAS/A-02-identidad-git.png)
![Rama principal y configuración global](CAPTURAS/A-03-rama-principal-configurada.png)

Se verificó la instalación y se configuraron el nombre, el correo noreply de GitHub y la rama predeterminada `main`. El listado confirma la identidad y la configuración activa. La corrección de la clave mal escrita `init.defaulbranch`.

Archivos/commits: configuración global; no modifica archivos del repositorio.

#### Hito 2. Configurar Git en Windows (Estudiante B)

Terminal de Windows, en el entorno de Diego.

| Comando | Para qué se usó |
|---|---|
| `git --version` | comprueba la versión de Git instalada en Windows |
| `python --version` | comprueba la versión de Python instalada |
| `git config --global user.name DiegoWilchez` | configura el nombre de autor de los commits de Diego |
| `git config --global user.email wilchez602@gmail.com` | configura el correo asociado a los commits de Diego |
| `git config --global init.defaultbranch main` | establece `main` como rama inicial predeterminada |
| `git config --global --list` | verifica la configuración global aplicada |

![Configuración de Git de Diego](CAPTURAS/01-config.jpg)

Se configuró la identidad de Diego y la rama inicial `main` para que sus commits queden atribuidos correctamente.

### 2. Repositorio local y remoto

#### Hito 3. Crear e inicializar el repositorio local (Estudiante A)

Carpeta: `~/Documents/MiBolsillo`; rama `main`; terminal de Mac.

Comandos:

| Comando | Para qué se usó |
|---|---|
| `mkdir MiBolsillo` | crea la carpeta del proyecto |
| `cd MiBolsillo` | entra en la carpeta del proyecto |
| `git init` | inicializa el repositorio local |
| `git status` | revisa la rama y el estado de los archivos |

![Inicialización del repositorio](CAPTURAS/A-04-inicializar-repositorio.png)
![Estado inicial de Git](CAPTURAS/A-05-estado-gitignore.png)
![Archivos iniciales sin seguimiento](CAPTURAS/A-07-archivos-sin-seguimiento.png)

| Comando | Para qué se usó |
|---|---|
| `git init` | crea el repositorio local en la carpeta del proyecto y establece `main` como rama inicial |
| `git status` | comprueba el estado del repositorio; primero confirma que está vacío y luego muestra `.gitignore`, `README.md` y `main.py` como archivos sin seguimiento |

Archivos: `.gitignore`, `README.md`, `main.py`.

#### Hito 4. Registrar la estructura base (Estudiante A)

Carpeta `MiBolsillo`, rama `main`, terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git add .gitignore` | prepara .gitignore para el commit |
| `git commit -m "docs: agregar .gitignore inicial"` | registra la configuración inicial de archivos ignorados |
| `git add README.md main.py` | prepara la documentación y el programa base |
| `git commit -m "feat: agregar estructura base con menu y README"` | registra la estructura inicial |
| `git log --oneline` | muestra el historial resumido |

![Commits iniciales](CAPTURAS/A-08-commits-iniciales.png)
![Historial inicial](CAPTURAS/A-09-historial-inicial.png)

Se guardó primero la configuración de archivos ignorados en `d9c2c45` y después la estructura inicial del proyecto en `fe07606`. El historial confirma ambos commits en `main`.

Archivos/commits: `.gitignore` (`d9c2c45`); `README.md` y `main.py` (`fe07606`).

#### Hito 5. Crear el repositorio remoto en GitHub y enlazarlo (Estudiante A)

Repositorio `Proyecto_Git_WilchesDiegoArauzCarlos`, público. Carpeta local `MiBolsillo`, rama `main`, terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git remote add origin <URL>` | enlaza el repositorio local con GitHub |
| `git remote -v` | verifica las direcciones de fetch y push |
| `git push -u origin main` | publica main y configura su seguimiento remoto |

![Creación del repositorio en GitHub](CAPTURAS/A-10-crear-repositorio-github.png)
![Verificación del repositorio local](CAPTURAS/A-11-verificar-repositorio-limpio.png)
![Remoto origin](CAPTURAS/A-12-configurar-remoto-origin.png)
![Primer push de main](CAPTURAS/A-13-primer-push-a-github.png)
![Archivos iniciales en GitHub](CAPTURAS/A-14-revisar-repositorio-en-github.png)

El remoto `origin` enlazó el repositorio local con GitHub. El primer push publicó `main` y estableció el seguimiento de `origin/main`.

### 3. Colaboración y sincronización

#### Hito 6. Clonar el proyecto y actualizar `main` (Estudiante B)

Carpeta de trabajo en Windows; rama `main`; PowerShell.

| Comando | Para qué se usó |
|---|---|
| `git clone <URL>` | crea una copia local del repositorio remoto |
| `git switch main` | cambia a la rama principal |
| `git pull` | descarga e integra los cambios remotos |

![Clonación del repositorio](CAPTURAS/02-clone.jpg)
![Pull de Diego a main](CAPTURAS/B-23-pull-de-diego-en-main.png)
![Actualización posterior por pull](CAPTURAS/05-pull.jpg)

`git clone` creó la copia local de Diego. Los `git pull` incorporaron los cambios publicados en `main` mediante fast-forward, incluida la actualización hasta `3a4cc7f` que muestra la evidencia correspondiente.

#### Hito 7. Revisar ramas y commits remotos (Estudiante A)

Carpeta `MiBolsillo`, rama `main`, terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git fetch --all --prune` | actualiza y limpia referencias de ramas remotas |
| `git branch -r` | lista las ramas remotas conocidas |
| `git show origin/feature/listar-total:main.py` | consulta main.py desde la rama remota de Diego |
| `git log origin/feature/listar-total --stat` | revisa commits y archivos modificados en esa rama |

![Ramas remotas y revisión de main.py](CAPTURAS/A-20-fetch-y-revision-remota.png)
![Historial y cambios de la rama de Diego](CAPTURAS/A-42-consultar-historial-listar-total.png)

`git fetch` actualizó las referencias remotas sin cambiar la rama local. `git show` y `git log --stat` permitieron inspeccionar el contenido y los cambios de Diego antes de integrarlos.

### 4. Trabajo en ramas

#### Hito 8. Desarrollar y publicar `feature/registrar-gasto` (Estudiante A)

Carpeta `MiBolsillo`; rama `feature/registrar-gasto`; terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git switch -c feature/registrar-gasto` | crea y cambia a la rama de funcionalidad |
| `git branch` | verifica las ramas locales |
| `git add main.py` | prepara main.py para el commit |
| `git commit -m "feat: agregar funcion registrar_gasto"` | registra el cambio en la rama |
| `git push -u origin feature/registrar-gasto` | publica la rama y configura su seguimiento remoto |

![Creación de la rama](CAPTURAS/A-15-crear-rama-registrar-gasto.png)
![Commit de registrar gasto](CAPTURAS/A-16-commit-registrar-gasto.png)
![Publicación de la rama](CAPTURAS/A-41-publicar-rama-registrar-gasto.png)
![Historial de la rama](CAPTURAS/A-43-verificar-rama-registrar-gasto.png)

La rama aisló el trabajo de registro de gastos antes de integrarlo. Los commits visibles incluyen `a1b7cdb`, `8e27714` y `fca7ae3`; el push publicó la rama en GitHub.

#### Hito 9. Trabajo de Diego en `feature/listar-total` (Estudiante B)

Rama `feature/listar-total`; Windows.

| Comando | Para qué se usó |
|---|---|
| `git branch` | muestra las ramas locales y permite verificar la rama activa |
| consulta del historial de `feature/listar-total` | revisa los commits de Diego; la captura muestra el registro histórico, aunque no permite confirmar el comando exacto de consulta |

![Rama e historial de Diego](CAPTURAS/03-rama.jpg)

Diego trabajó en su rama y registró `92a0082`, `1a0c164`, `ea7573e` y `fbfd737`. La captura del historial documenta la rama y sus commits.

#### Hito 10. Integrar `feature/registrar-gasto` sin conflicto (Estudiante A)

Carpeta `MiBolsillo`; rama destino `main`; terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git checkout main` | cambia a la rama destino |
| `git pull` | actualiza main antes de integrar |
| `git merge --no-ff feature/registrar-gasto -m "feat: unir feature/registrar-gasto a main"` | integra la funcionalidad conservando un commit de merge |
| `git push` | publica el merge en GitHub |
| `git log --oneline --graph` | verifica el historial y la unión de ramas |

![Merge de registrar-gasto a main](CAPTURAS/A-44-merge-registrar-gasto-a-main.png)
![Grafo del merge](CAPTURAS/A-45-grafo-merge-registrar-gasto.png)

El merge incorporó la funcionalidad a `main` sin conflicto y creó `e9f3745`. El push publicó el resultado y el grafo permite verificar la relación entre las ramas.

#### Hito 11. Integrar `feature/listar-total` con conflicto (Estudiante A)

Carpeta `MiBolsillo`; rama destino `main`; terminal de Mac y VS Code.

| Comando | Para qué se usó |
|---|---|
| `git fetch --all --prune` | actualiza las ramas remotas |
| `git log --oneline --graph --all` | inspecciona el historial de todas las ramas |
| `git diff main origin/feature/listar-total --stat` | resume diferencias entre main y la rama de Diego |
| `git merge --no-ff origin/feature/listar-total -m "feat: unir feature/listar-total a main"` | intenta integrar la rama remota conservando el commit de merge |

![Comparación de ramas](CAPTURAS/A-25-diferencias-rama-listar-total.png)
![Conflicto de merge en main.py](CAPTURAS/A-26-conflicto-al-unir-listar-total.png)
![Estado del conflicto](CAPTURAS/A-27-estado-del-conflicto.png)
![Resolución del conflicto en VS Code](CAPTURAS/A-28-resolver-conflicto-en-vscode.png)
![Estado posterior a la resolución](CAPTURAS/A-30-estado-tras-resolver-conflicto.png)

La integración produjo un conflicto de contenido en `main.py`, porque ambas ramas cambiaron el título del menú. En VS Code se conservó la versión actual `(v1.0)`. Después se registró la resolución y se completó el merge.

| Comando | Para qué se usó |
|---|---|
| `git add main.py` | marca como resuelto el archivo con conflicto |
| `git commit --no-edit` | completa el merge usando el mensaje preparado |
| `git push` | publica el merge resuelto |

![Commit y push del merge](CAPTURAS/A-32-commit-y-push-merge.png)
![Historial de main después del merge](CAPTURAS/A-33-grafo-merge-en-main.png)

El commit `ca413de` cerró la integración y el push actualizó `main` en GitHub.

### 5. Correcciones y validación

#### Hito 12. Crear `fix/validar-valor` y validar datos (Estudiante A)

Carpeta `MiBolsillo`; rama `fix/validar-valor`; terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git pull` | actualiza main antes de abrir la rama de corrección |
| `git switch -c fix/validar-valor` | crea y activa la rama de correcciones |
| `git branch` | comprueba las ramas locales |
| `git add main.py` | prepara la validación del valor |
| `git commit -m "fix: validar que el valor sea un numero entero mayor que cero"` | registra la validación |
| `git commit -m "fix: normalizar categoria con strip y capitalize"` | registra la normalización de categoría |
| `git add opciones.py` | prepara el ajuste de presentación de gastos |
| `git commit -m "style: mostrar nombres de campos en listar_gastos"` | registra el ajuste de formato |

![Creación de la rama de corrección](CAPTURAS/A-36-crear-rama-validar-valor.png)
![Commit de normalización de categoría](CAPTURAS/A-18-commit-normalizar-categoria.png)
![Commit de validación de valor](CAPTURAS/A-46-commit-validar-valor.png)
![Commits y log de listar gastos](CAPTURAS/A-19-commit-listar-gastos-y-log.png)
![Commit de espaciado del menú](CAPTURAS/A-39-commit-espaciado-menu.png)

La rama agrupó ajustes de validación y presentación. Las capturas muestran, entre otros, `e74c5bd`, `48c780c`, `3092086` y `40fbb97`. El historial muestra que el merge final de esta rama quedó registrado en `973fb5e`.

#### Hito 13. Publicar la rama de corrección e integrarla a main (Estudiante A)

Carpeta `MiBolsillo`; ramas `fix/validar-valor` y `main`; terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git push -u origin fix/validar-valor` | publica la rama de corrección y configura seguimiento |
| `git push` | publica el avance de main tras el merge |

![Push de la rama y actualización de main](CAPTURAS/A-21-push-rama-fix.png)
![Grafo con el merge 973fb5e](CAPTURAS/A-22-push-merge-fix-y-grafo.png)

La evidencia confirma que la rama se publicó y que `main` avanzó a `973fb5e`, con el merge de `fix/validar-valor`.

### 6. Datos locales y sincronización

#### Hito 14. Guardar gastos en archivo local (Estudiante A) y actualizar copia (Estudiante B)

El commit indicado para esta funcionalidad es `3a4cc7f`. El archivo `gastos.txt` está incluido en `.gitignore`, por lo que el repositorio comparte el código y no los datos locales.

![Diego actualiza main mediante pull](CAPTURAS/B-51-pull-de-gastos-txt.jpg)
![Prueba de registro en Windows](CAPTURAS/B-50-prueba-gasto-persistido.jpg)

Diego hizo `git pull` fast-forward para recibir la funcionalidad y probó el registro en Windows. La captura muestra contenido de `gastos.txt` en su copia local.

### 7. Revertir un commit

#### Hito 15. Revertir el commit con error (Estudiante B)

En `main` de la copia de Diego en Windows:

| Comando | Para qué se usó |
|---|---|
| `git pull` | incorpora los cambios recientes de main |
| `git revert 7c614ef --no-edit` | crea un commit que revierte el cambio identificado |
| `git push` | publica el revert |
| `git log --oneline` | verifica el nuevo commit y el historial |

![Revert y push desde Windows](CAPTURAS/B-52-revert-y-push.jpg)
![Historial del revert en GitHub](CAPTURAS/A-48-historial-de-revert-en-github.jpg)

El commit `7c614ef` introdujo el cálculo incorrecto del total. Diego creó el revert `56280b8` y lo publicó; el historial de GitHub muestra ambos commits. La evidencia disponible confirma la operación y el resultado registrado.


### 9. Limpieza de ramas integradas

#### Hito 16. Eliminar ramas locales y remotas ya integradas (Estudiante A)

Carpeta `MiBolsillo`, rama activa `main`, terminal de Mac.

| Comando | Para qué se usó |
|---|---|
| `git branch -d feature/registrar-gasto` | elimina la rama local de funcionalidad después de integrarla en `main` |
| `git branch -d fix/validar-valor` | elimina la rama local de corrección después de integrarla en `main` |
| `git push origin --delete feature/listar-total` | elimina la rama remota de Diego ya integrada |
| `git push origin --delete feature/registrar-gasto` | elimina la rama remota de funcionalidad ya integrada |
| `git push origin --delete fix/validar-valor` | elimina la rama remota de corrección ya integrada |
| `git branch` | comprueba las ramas locales restantes |
| `git branch -r` | comprueba las ramas remotas restantes |

![Ramas existentes antes de la limpieza](CAPTURAS/A-53-ramas-antes-de-limpiar.png)
![Eliminación de ramas locales y remotas](CAPTURAS/A-54-eliminar-ramas.png)
![Verificación final: solo main permanece](CAPTURAS/A-55-verificar-limpieza.png)

Se eliminaron las ramas locales y remotas que ya habían sido integradas. La verificación final mostró `main` como única rama local y `origin/main` junto con `origin/HEAD` como referencias remotas.
