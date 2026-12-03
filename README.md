<img src="img/hero.svg" width="100%" alt="Alberto Dorado, market risk and portfolios. Animated chart of 200 simulated years of an equity portfolio." />

I'm doing an MSc in Financial Analytics & AI in Finance at UCJC, in Madrid. I work mostly in Python, on market risk and portfolios. The chart above is one year of an equity portfolio simulated from its real daily returns, with the worst 5% of years in red.

## Risk and portfolios

Every chart here comes from [quant-portfolio](https://github.com/albertodoradofernandez-sys/quant-portfolio), five projects with their code, data and tests.

<table>
  <tr>
    <td colspan="2">
      <a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/03-var-cvar"><img src="img/var.svg" width="100%" alt="Daily returns in 2020 against the 99% VaR" /></a>
      <br><b><a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/03-var-cvar">Market risk</a></b><br>
      The crash of 2020 against the 99% VaR of my model, in blue. Only the three red days lost more. Of the four models I tested since 2011, this is the only one that passed the Kupiec test.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/02-portfolio-optimization"><img src="img/frontier.svg" width="100%" alt="Random portfolios and the efficient frontier" /></a>
      <br><b><a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/02-portfolio-optimization">Portfolio optimisation</a></b><br>
      The red portfolio has the best Sharpe ratio on paper. Since 2019, equal weights (white) did better: 1.37 against 1.22.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/01-momentum-rotation"><img src="img/momentum.svg" width="100%" alt="Ranking of 48 momentum settings before and after 2024" /></a>
      <br><b><a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/01-momentum-rotation">Momentum</a></b><br>
      48 versions of one strategy, ranked up to 2023 on the left and from 2024 on the right. The best ones, in red, ended near the bottom.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/05-factor-models"><img src="img/betas.svg" width="100%" alt="One-year beta of four technology stocks since 2015" /></a>
      <br><b><a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/05-factor-models">Factor models</a></b><br>
      Beta moves a lot. AMD's, in red, has gone from 0.9 to 3.4 since 2015.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/04-option-pricing"><img src="img/options.svg" width="100%" alt="Price of a call option as expiry gets closer" /></a>
      <br><b><a href="https://github.com/albertodoradofernandez-sys/quant-portfolio/tree/main/04-option-pricing">Option pricing</a></b><br>
      A call option losing its time value. Black-Scholes and Monte Carlo give the same price, 22.66.
    </td>
  </tr>
</table>

## Autopilot

<a href="https://github.com/albertodoradofernandez-sys/autopilot-updates/releases/latest"><img src="img/autopilot.svg" width="100%" alt="Autopilot. A rotation strategy against buying and holding, before and after 2024." /></a>

A Windows app to manage your own money and test investing ideas before using them. Built with Rust and Tauri. [Download it](https://github.com/albertodoradofernandez-sys/autopilot-updates/releases/latest).

- **Your money:** accounts, debts and investments in one place, with your net worth at current prices.
- **Your plan:** how much to keep as a cushion, how much to invest each month, your goals, and a simulator for "what if" questions.
- **Markets:** charts for stocks, funds, indexes and crypto, and news about what you own.
- **Strategy tests:** monthly rotation, trend rules and a trading bot, always with simulated money and compared with buying and holding.
- **Assistant:** ask about your money by voice or text, or tell it what has changed and it updates the app.

The chart shows one of those tests since 2021. The strategy (green) was tuned with data up to 2023, and the shaded part is what came after. It beat the S&P 500 (blue), but since 2024 it made less than simply holding all the assets (purple).

## Master's thesis

A Streamlit app that scores how optimistic the chairman's letters of IBEX 35 companies are and compares that with their results. I'll publish the code after the defense, in July 2027.

## Ascend

<a href="https://github.com/albertodoradofernandez-sys/ascend-datos"><img src="https://raw.githubusercontent.com/albertodoradofernandez-sys/ascend-datos/main/docs/logo.svg" width="72" align="left" alt="Ascend" /></a>

A free Windows app for AION 2 players. It compares your character with the top of its class and tells you what to upgrade first. Built with Rust, Tauri and Svelte.<br>
[Download it](https://github.com/albertodoradofernandez-sys/ascend-datos/releases/latest) or [use it in the browser](https://ascend.albertodoradofernandez.workers.dev).

<br clear="left">

<details>
<summary>En español</summary>
<br>

Estudio el Máster en Financial Analytics e IA aplicada a las finanzas en la UCJC, en Madrid. Trabajo sobre todo con Python, en riesgo de mercado y carteras.

Los gráficos salen de [quant-portfolio](https://github.com/albertodoradofernandez-sys/quant-portfolio), cinco proyectos de VaR, optimización de carteras, momentum, modelos de factores y valoración de opciones. Mi TFM mide el optimismo de las cartas del presidente de las empresas del IBEX 35 y lo compara con sus resultados. También he hecho [Autopilot](https://github.com/albertodoradofernandez-sys/autopilot-updates), una app para llevar tus cuentas e inversiones, planificar el ahorro, seguir los mercados y probar estrategias con dinero simulado, con un asistente por voz, y [Ascend](https://github.com/albertodoradofernandez-sys/ascend-datos), una app gratuita para jugadores de AION 2.

</details>
