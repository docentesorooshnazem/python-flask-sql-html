Ecco un esempio di soluzioni minime per tutti e 15 gli esercizi richiesti. Il codice non include CSS, solo HTML di base.

---

# 🟢 Risposte Domande di Base

1. **Pagina con titolo e paragrafo**
```html
<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>Il mio primo sito</title>
</head>
<body>
  <p>Benvenuti nel mio sito</p>
</body>
</html>
```

2. **Immagine con alt**
```html
<img src="immagine.jpg" alt="Descrizione dell'immagine">
```

3. **Lista non ordinata di hobby**
```html
<ul>
  <li>Calcio</li>
  <li>Musica</li>
  <li>Lettura</li>
</ul>
```

4. **Link a Google**
```html
<a href="https://www.google.com">Vai su Google</a>
```

5. **Header e Footer**
```html
<header>
  <h1>Benvenuti</h1>
</header>

<footer>
  <p>&copy; 2025 Il Mio Sito</p>
</footer>
```

---

# 🟡 Risposte Domande Intermedie

6. **Tabella semplice**
```html
<table border="1">
  <tr>
    <th>Nome</th>
    <th>Età</th>
  </tr>
  <tr>
    <td>Mario</td>
    <td>20</td>
  </tr>
  <tr>
    <td>Lucia</td>
    <td>22</td>
  </tr>
  <tr>
    <td>Anna</td>
    <td>25</td>
  </tr>
</table>
```

7. **Modulo semplice**
```html
<form action="#" method="post">
  <label for="nome">Nome:</label>
  <input type="text" id="nome" name="nome"><br><br>

  <label for="email">Email:</label>
  <input type="email" id="email" name="email"><br><br>

  <button type="submit">Invia</button>
</form>
```

8. **Menu di navigazione**
```html
<nav>
  <a href="#home">Home</a> |
  <a href="#servizi">Servizi</a> |
  <a href="#contatti">Contatti</a>
</nav>
```

9. **Sezioni**
```html
<section id="chi-siamo">
  <h2>Chi siamo</h2>
  <p>Descrizione della nostra azienda.</p>
</section>

<section id="servizi">
  <h2>I nostri servizi</h2>
  <p>Elenco dei servizi offerti.</p>
</section>
```

10. **Articolo**
```html
<article>
  <h2>Notizia importante</h2>
  <p>Oggi abbiamo lanciato il nuovo sito web!</p>
</article>
```

---

# 🔴 Risposte Domande Avanzate

11. **Pagina completa**
```html
<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>Pagina Completa</title>
</head>
<body>
<header>
  <h1>Benvenuti</h1>
</header>

<nav>
  <a href="#home">Home</a> |
  <a href="#blog">Blog</a> |
  <a href="#contatti">Contatti</a>
</nav>

<main>
  <section id="blog">
    <article>
      <h2>Primo articolo</h2>
      <p>Testo del primo articolo.</p>
    </article>
  </section>
</main>

<footer>
  <p>&copy; 2025 Il Mio Sito</p>
</footer>
</body>
</html>
```

12. **Tabella con colspan**
```html
<table border="1">
  <tr>
    <th>Nome</th>
    <th>Età</th>
    <th>Paese</th>
  </tr>
  <tr>
    <td>Mario</td>
    <td>20</td>
    <td>Italia</td>
  </tr>
  <tr>
    <td colspan="2">Lucia</td>
    <td>Spagna</td>
  </tr>
  <tr>
    <td>Anna</td>
    <td>25</td>
    <td>Francia</td>
  </tr>
</table>
```

13. **Modulo avanzato**
```html
<form action="#" method="post">
  <label for="nome">Nome:</label>
  <input type="text" id="nome" name="nome"><br><br>

  <label for="email">Email:</label>
  <input type="email" id="email" name="email"><br><br>

  <label for="password">Password:</label>
  <input type="password" id="password" name="password"><br><br>

  <label>Genere:</label>
  <input type="radio" name="genere" value="M"> M
  <input type="radio" name="genere" value="F"> F<br><br>

  <label>Accetto i termini:</label>
  <input type="checkbox" name="termini"><br><br>

  <label for="paese">Paese:</label>
  <select id="paese" name="paese">
    <option>Italia</option>
    <option>Spagna</option>
    <option>Francia</option>
  </select><br><br>

  <button type="submit">Invia</button>
</form>
```

14. **Div come scheda prodotto**
```html
<div>
  <h2>Prodotto A</h2>
  <img src="prodotto.jpg" alt="Prodotto A">
  <p>Descrizione del prodotto A.</p>
</div>
```

15. **Sezione Blog con due articoli**
```html
<section id="blog">
  <article>
    <h2>Articolo 1</h2>
    <p>Data: 01/10/2025</p>
    <p>Contenuto del primo articolo.</p>
  </article>

  <article>
    <h2>Articolo 2</h2>
    <p>Data: 02/10/2025</p>
    <p>Contenuto del secondo articolo.</p>
  </article>
</section>
```

