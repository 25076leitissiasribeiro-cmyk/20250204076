# Website Portofóliu Pessoál ho Django no MySQL

Projeto base tuir proposta: **Desenvolvimento Website Portofóliu Pessoál Utilizando Python Django no Database MySQL**.

## 1. Requisitos

- Python 3.10 ka foun liu
- MySQL Server no MySQL Workbench (opisionál)
- Visual Studio Code

## 2. Kria ambiente virtual

Windows (PowerShell/CMD):

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Instala dependénsia

```bash
pip install -r requirements.txt
```

## 4. Kria database MySQL

Ita bele loke MySQL Workbench ka terminal MySQL no hala'o:

```sql
CREATE DATABASE db_portfolio CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 5. Konfigura koneksaun

Edita `portfolio_site/settings.py` no troka:
- `NAME`: `db_portfolio`
- `USER`: username MySQL (default iha projetu: `root`)
- `PASSWORD`: password MySQL iha ita-nia komputadór
- `HOST`: `localhost`
- `PORT`: `3306`

Di'ak liu, tau password iha variável ambiente `DB_PASSWORD`:

Windows PowerShell:
```powershell
$env:DB_PASSWORD="ita-nia-password"
```

Linux/macOS:
```bash
export DB_PASSWORD="ita-nia-password"
```

Se MySQL iha password mamuk, bele husik variável `DB_PASSWORD` mamuk.

## 6. Kria tabela (migration)

```bash
python manage.py makemigrations
python manage.py migrate
```

## 7. Kria administradór

```bash
python manage.py createsuperuser
```

Hatama username, email no password.

## 8. Hahú website

```bash
python manage.py runserver
```

- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## 9. Hatama kontéudu

Login ba `/admin/` no hatama Profile, Education, Skill, Project no Experience. ContactMessage sei mosu bainhira visitante haruka mensajen.

## Fitur inkluidu

- Home: naran, fotografia, profisaun, introdusaun no Contact Me
- About Me: biografia no kontaktu
- Education: lista edukasaun
- Skills: lista abilidade
- Projects: lista projetu ho imajen, teknolojia no link
- Experience: opsionál
- Contact: form atu haruka mensajen
- Django Admin: login/logout no jestaun kontéudu

## Nota

1. Troka dadus ezemplu iha Admin ho ita-nia dadus loos.
2. Upload fotografia perfil no projetu liuhusi Admin.
3. `DEBUG=True` no `SECRET_KEY` iha konfigurasaun ne'e ba dezenvolvimentu lokal de'it. La uza konfigurasaun ne'e diretamente iha servidor publikasaun.
4. Se instalasaun MySQL la iha, projeto sei la konekta; tenki instala no hahú MySQL Server uluk.
