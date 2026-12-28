# Traducciones al español — Ultimatums, Boons & Refractions

Este archivo es la **fuente** de las traducciones al español de la comunidad (Rincón
Miskatonic) para la sección de Ultimatums, Boons & Refractions, mientras no haya traducción
oficial. Lo lee `tools/ub_es.py` y las inyecta en el grimoire español.

### Cómo rellenar

- Rellena SOLO los campos `ES-...:`. No toques los `##`, ni las líneas que empiezan por `>`
  (son la referencia en inglés, se ignoran).
- `ES-NOMBRE:` → el nombre de la carta en español, en la MISMA línea tras los dos puntos.
- `ES-TEXTO:` → el texto de reglas en español. Va en las líneas de DEBAJO (puede ocupar
  varias líneas y varios párrafos; separa párrafos con una línea en blanco). Termina en el
  siguiente `##` o al final del archivo.
- `ES-CAMPAÑA: Vástagos de la sangre` / `ESCENARIO:` (solo refracciones) → nombre en español de la campaña/escenario
  (p. ej. `Vástagos de la sangre`). En la misma línea.
- Una carta con `ES-NOMBRE` y `ES-TEXTO` vacíos se queda en inglés con su aviso. Puedes
  rellenar las que quieras e ir añadiendo poco a poco.

### Formato del texto (igual que el inglés de referencia)

- Iconos del juego: escríbelos entre corchetes, p. ej. `[perinvestigator]` (por investigador),
  `[blood]` (ficha de sangre, Vástagos de la sangre), `[combat]`, `[willpower]`, `[skull]`,
  `[cultist]`, `[autofail]`, `[eldersign]`, `[bless]`, `[curse]`… (los mismos tokens que ves en la
  referencia en inglés de cada carta).
- Negrita: `**texto**`. Cursiva: `*texto*`. Negrita+cursiva, para los **rasgos de carta**
  (p. ej. _Monster_, _Civilian_): `***texto***` o `**_texto_**` (las dos valen; en la referencia
  en inglés verás `**_Monster_**`).

Todas estas cartas se acreditarán como **traducidas por Rincón Miskatonic** (hasta que llegue
la traducción oficial). Si una carta la tradujo otra persona, añade una línea `ES-POR: Nombre`.

Si el texto de una carta ya es **oficial** (por ejemplo, porque viene en la FAQ en español), pon
`ES-POR: oficial`: la carta se verá en español, pero sin «Traducido por Rincón Miskatonic».

---

# Grimorio 1.1 (añadidas en el grimorio, aún sin español)

## ultimatum-of-malevolence

> **Ultimatum of Malevolence** · _Grimorio 1.1_
>
> Easy or Standard difficulty only. While playing, use the “Hard/Expert” side of the scenario reference card.

ES-NOMBRE: Ultimátum de malevolencia
ES-POR: oficial
ES-TEXTO: Sólo en dificultad fácil o normal. Al jugar, usa el lado “Difícil/Experto” de la carta de referencia de escenario.

## ultimatum-of-the-spiral

> **Ultimatum of the Spiral** · _Grimorio 1.1_
>
> Campaign Mode only. After an investigator is defeated, add 1 random basic weakness to their deck.

ES-NOMBRE: Ultimátum de la espiral
ES-POR: oficial
ES-TEXTO: Sólo modo de campaña. Después de que un investigador quede derrotado, añade 1 Debilidad básica aleatoria a su mazo.

## boon-of-nodens

> **Boon of Nodens** · _Grimorio 1.1_
>
> Hard or Expert difficulty only. While playing, use the “Easy/Standard” side of the scenario reference card.

ES-NOMBRE: Ayuda de Nodens
ES-TEXTO: Sólo en dificultad difícil o experto. Al jugar, usa el lado “Fácil/Normal” de la carta de referencia de escenario.

## boon-of-persephone

> **Boon of Persephone** · _Grimorio 1.1_
>
> Campaign Mode only. If an investigator is defeated, they gain 3 additional experience.

ES-NOMBRE: Ayuda de Perséfone
ES-POR: oficial
ES-TEXTO: Sólo modo de campaña. Si un investigador queda derrotado, obtiene 3 puntos de experiencia adicionales.

## boon-of-the-morrigan

> **Boon of the Morrígan** · _Grimorio 1.1_
>
> When a player would add a random basic weakness to their deck during deckbuilding, they instead draw three random basic weaknesses, return one of their choice to the collection, and select one at random from the remaining two. The selected weakness is added to their deck.

ES-NOMBRE: Ayuda de Morrígan
ES-POR: oficial
ES-TEXTO: Cuando un jugador fuese a añadir una Debilidad básica aleatoria a su mazo durante la creación de mazos, en vez de eso roba tres Debilidades básicas aleatorias, devuelve una de su elección a la colección y selecciona una al azar de entre las dos restantes. La Debilidad seleccionada se añade a su mazo.

---

# Grimorio 1.2 (añadidas en el grimorio, aún sin español)

Borrador de traducción para revisar: términos tomados del grimorio y la FAQ en español
(palabra clave Depredador, ficha numérica, carta característica, Debilidad básica, tamaño de
mazo, trauma físico/mental). «Modo Campaña Épica» es nuestra propuesta: el grimorio español aún
no tiene ese modo.

## ultimatum-of-bloodlust

> **Ultimatum of Bloodlust** · _Grimorio 1.2_
>
> Each Child of Blood enemy gains the predator keyword.
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum de la sed de sangre
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: Cada Enemigo Vástago de la sangre obtiene la palabra clave Depredador.

## ultimatum-of-the-social-contract

> **Ultimatum of the Social Contract** · _Grimorio 1.2_
>
> Priscilla Thomas cannot be damaged except via the predator keyword.
>
> Campaña (EN): Children of Blood · Escenario (EN): Blood Money

ES-NOMBRE: Ultimátum del contrato social
ES-CAMPAÑA: Vástagos de la sangre
ES-ESCENARIO: Dinero de sangre
ES-TEXTO: No se puede infligir daño a Priscilla Thomas salvo mediante la palabra clave Depredador.

## ultimatum-of-baggage

> **Ultimatum of Baggage** · _Grimorio 1.2 · Modo Campaña Épica_
>
> When transferring a surviving investigator to a new campaign, increase their minimum deck size by 5.

ES-NOMBRE: Ultimátum del lastre
ES-TEXTO: Al trasladar a un investigador superviviente a una nueva campaña, aumenta en 5 su tamaño mínimo de mazo.

## ultimatum-of-decay

> **Ultimatum of Decay** · _Grimorio 1.2 · Modo Campaña Épica_
>
> At the start of each campaign, reveal chaos tokens from the chaos bag until you reveal a non-symbol token. Replace that token with a chaos token of a value 1 lower for the rest of the campaign. Repeat this process for each campaign you have won during this epic campaign.

ES-NOMBRE: Ultimátum de la decadencia
ES-TEXTO: Al comienzo de cada campaña, revela fichas de Caos de la bolsa de caos hasta revelar una ficha numérica. Sustituye esa ficha por una ficha de Caos de un valor 1 inferior durante el resto de la campaña. Repite este proceso por cada campaña que hayas ganado durante esta campaña épica.

## ultimatum-of-the-eye

> **Ultimatum of The Eye** · _Grimorio 1.2 · Modo Campaña Épica_
>
> At the start of each campaign, choose 1 Ultimatum *(from either the normal list or the Epic Campaign Mode-specific list)* to become active for the rest of this epic campaign.

ES-NOMBRE: Ultimátum del Ojo
ES-TEXTO: Al comienzo de cada campaña, elige 1 Ultimátum *(de la lista normal o de la lista específica del Modo Campaña Épica)* que pasa a estar activo durante el resto de esta campaña épica.

## ultimatum-of-loss

> **Ultimatum of Loss** · _Grimorio 1.2 · Modo Campaña Épica_
>
> At the end of each campaign, each player randomly chooses 1 non-weakness, non-signature card from their investigator’s deck. All copies of that card are removed from that player’s collection for the rest of the epic campaign *(they cannot be included in any decks built from that collection, or found by any effect that searches that collection)*.

ES-NOMBRE: Ultimátum de la pérdida
ES-TEXTO: Al final de cada campaña, cada jugador elige al azar 1 carta del mazo de su investigador que no sea una Debilidad ni una carta característica. Todas las copias de esa carta se retiran de la colección de ese jugador durante el resto de la campaña épica *(no pueden incluirse en ningún mazo creado a partir de esa colección, ni encontrarse mediante ningún efecto que busque en esa colección)*.

## boon-of-wisdom

> **Boon of Wisdom** · _Grimorio 1.2 · Modo Campaña Épica_
>
> When resetting a surviving investigator’s deck between campaigns, that investigator may retain up to 3 experience for each weakness card in their deck *(including signature, basic, and campaign weaknesses)*.

ES-NOMBRE: Ayuda de la sabiduría
ES-TEXTO: Al reiniciar el mazo de un investigador superviviente entre campañas, ese investigador puede conservar hasta 3 de experiencia por cada carta de Debilidad de su mazo *(incluidas las Debilidades características, básicas y de campaña)*.

## boon-of-recovery

> **Boon of Recovery** · _Grimorio 1.2 · Modo Campaña Épica_
>
> When transferring a surviving investigator to a new campaign, remove up to 2 physical and/or mental trauma from that investigator.

ES-NOMBRE: Ayuda de la recuperación
ES-TEXTO: Al trasladar a un investigador superviviente a una nueva campaña, retira hasta 2 traumas físicos y/o mentales de ese investigador.

## forbidden-boon-of-the-immortals

> **Forbidden Boon of the Immortals** · _Grimorio 1.2 · Prohibida_
>
> Do not reset each surviving investigator’s deck between campaigns.
>
> ***Designer Note:*** *We recommend using at least two of the Epic Campaign Mode-specific ultimatums, in particular the Ultimatum of Baggage and the Ultimatum of Loss, to bring some of the extreme power of this boon in line.*

ES-NOMBRE: Ayuda prohibida de los inmortales
ES-TEXTO: No reinicies el mazo de cada investigador superviviente entre campañas.

***Nota del diseñador:*** *Recomendamos usar al menos dos de los ultimátums exclusivos del Modo Campaña Épica, en particular el Ultimátum del lastre y el Ultimátum de la pérdida, para contener parte del poder desmesurado de esta ayuda.*

---

# Cultist Challenges 2026 (cartas fan)

## ultimatum-of-maddening-truth

> **Ultimatum of Maddening Truth** · _Cultist Challenges 2026_
>
> Each investigator that controls more than 1 [perinvestigator] clues gets –2 sanity.

ES-NOMBRE: Ultimátum de verdad enloquecedora
ES-TEXTO: Cada investigador que controle más de 1 pista [perinvestigator] recibe -2 de cordura.

## ultimatum-of-torment

> **Ultimatum of Torment** · _Cultist Challenges 2026_
>
> When you draw a signature weakness, reveal it and take 1 horror.

ES-NOMBRE: Ultimátum del tormento
ES-TEXTO: Cuando robes una Debilidad característica, revélala y recibe 1 punto de horror.

## ultimatum-of-nihilism

> **Ultimatum of Nihilism** · _Cultist Challenges 2026_
>
> Each time an investigator reveals, cancels, or ignores an autofail token, that investigator takes 1 damage or 1 horror.

ES-NOMBRE: Ultimátum de nihilismo
ES-TEXTO: Cada vez que un investigador revele, cancele o ignore una ficha de fracaso automático: ese investigador debe recibir 1 punto de daño o 1 punto de horror.

## ultimatum-of-thin-blood

> **Ultimatum of Thin Blood** · _Cultist Challenges 2026_
>
> Whenever you seal a [blood] token on your investigator, also take a direct damage.
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum de la sangre débil
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: Después de sellar una ficha [blood] en tu investigador: recibe 1 punto de daño directo.

## ultimatum-of-regret

> **Ultimatum of Regret** · _Cultist Challenges 2026_
>
> Whenever a **_Civilian_** enemy is defeated, each investigator takes a direct horror and a mental trauma.
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum del arrepentimiento
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: Después de que un Enemigo **_Civil_** sea derrotado: cada investigador en juego recibe 1 punto de horror directo y sufre 1 trauma mental.

## ultimatum-of-blood-frenzy

> **Ultimatum of Blood Frenzy (campaign)** · _Cultist Challenges 2026_
>
> The first time a **_Monster_** enemy attacks you each round, if you have a [blood] token sealed on your investigator: Release a [blood] token and the enemy attacks you an additional time.
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum del frenesí sangriento (campaña)
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: La primera vez que un Enemigo **_Monstruo_** te ataque en cada ronda, si tienes una ficha de [blood] sellada en tu investigador: Libera una ficha [blood] sellada y ese Enemigo te ataca una vez adicional.

## ultimatum-of-accursed-blood

> **Ultimatum of Accursed Blood** · _Cultist Challenges 2026_
>
> Treat the modifier of each revealed [blood] token as –2 instead of –1.
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum de sangre maldita
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: Trata el modificador de las fichas [blood] reveladas como –2 en lugar de –1.

## ultimatum-of-cold-blood

> **Ultimatum of Cold Blood** · _Cultist Challenges 2026_
>
> In addition to their normal effect, [blood] tokens gain the following effect: “If another [blood] token is revealed from the chaos bag during the same test, immediately end the ‘reveal chaos tokens’ step of the skill test and resolve the test as an automatic failure.”
>
> Campaña (EN): Children of Blood

ES-NOMBRE: Ultimátum de sangre fría
ES-CAMPAÑA: Vástagos de la sangre
ES-TEXTO: De forma adicional a sus efectos, las fichas [blood] obtienen el siguiente efecto: “Si se revela otra ficha [blood] de la bolsa de caos durante la misma prueba, termina inmediatamente el paso ‘Revela la ficha de Caos’ y resuelve la prueba como un fracaso automático.”

## ultimatum-of-hostility

> **Ultimatum of Hostility** · _Cultist Challenges 2026_
>
> The residents of Arkham aren’t cooperative with the investigator’s attempts to keep them out of harm’s way. Based on the difficulty, replace one (Easy), two (Standard/Hard), or three (Expert) of the Waterfront Civilians with Bystanders from the Arkham Horror: The Card Game (2026) Core Set. When instructed to spawn a **_Civilian_**, draw one of the four civilians at random to spawn.
>
> Campaña (EN): Children of Blood · Escenario (EN): River of Blood

ES-NOMBRE: Ultimátum de la hostilidad
ES-CAMPAÑA: Vástagos de la sangre
ES-ESCENARIO: Río de sangre
ES-TEXTO: Los habitantes de Arkham no colaboran con los intentos del investigador de mantenerlos a salvo de los peligros. En base a la dificultad del juego, reemplaza un (Fácil), dos (Normal/Difícil) o tres (Experto) Enemigos Civil ribereño por Enemigos Transeúnte de la caja base de Arkham Horror: El juego de cartas (2026). Cuando se indique que debe aparecer un **_Civil_**, roba aleatoriamente uno de los cuatro Enemigos **_Civil_**.

## ultimatum-of-the-horde

> **Ultimatum of the Horde** · _Cultist Challenges 2026_
>
> Each copy of Child of Blood gains surge. During Setup, also gather the three copies of Child of Blood from the Blood Money encounter set.
>
> Campaña (EN): Children of Blood · Escenario (EN): New Horizons

ES-NOMBRE: Ultimátum de la horda
ES-CAMPAÑA: Vástagos de la sangre
ES-ESCENARIO: Nuevos horizontes
ES-TEXTO: Cada copia de Vástago de la sangre obtiene oleada. Durante la preparación, reúne también las tres copias de Vástago de la sangre del conjunto de encuentros Dinero de sangre.

## ultimatum-of-blood-frenzy-blood-money

> **Ultimatum of Blood Frenzy (scenario)** · _Cultist Challenges 2026_
>
> While a **_Monster_** enemy is at their location, Suspicious Guests and Priscilla Thomas can not be parlayed with.
>
> Campaña (EN): Children of Blood · Escenario (EN): Blood Money

ES-NOMBRE: Ultimátum del frenesí sangriento (escenario)
ES-CAMPAÑA: Vástagos de la sangre
ES-ESCENARIO: Dinero de sangre
ES-TEXTO: Mientras un Enemigo **_Monstruo_** esté en su Lugar, no se puede Negociar con Priscilla Thomas ni con el Invitado sospechoso.
