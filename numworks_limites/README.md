# Limites pas à pas — NumWorks (MicroPython)

Un professeur particulier de calcul de limites pour la calculatrice NumWorks.
On saisit f(x) et le point (nombre, `+inf` ou `-inf`). Le programme affiche le
résultat puis la correction **étape par étape** : substitution, forme
indéterminée, factorisation, simplification, théorèmes utilisés.

## Installation (12 scripts)

1. Sur https://my.numworks.com/python, créez **12 scripts** avec exactement ces noms :
   `lim1.py`, `lim2.py`, …, `lim11.py` et `limites.py`.
2. Copiez dans chacun le contenu du fichier du même nom.
3. Envoyez-les sur la calculatrice (câble USB + navigateur).
4. Sur la calculatrice : Python → `limites.py` → exécuter.

Les autres fichiers (`lim1` … `lim11`) ne se lancent pas seuls. Ils sont
importés par `limites.py`.

## Configuration requise

- Epsilon 19 ou plus récent : tas Python d'environ 64 Ko. Le programme utilise
  au plus environ 54 Ko, mesuré sur un MicroPython 32 bits.
- Environ 38 Ko de mémoire de scripts. Si besoin, supprimez d'autres scripts.
- Sur l'ancienne N0100 ou un firmware plus ancien (tas de 32 Ko), l'import
  échouera avec `MemoryError`.
- Si les symboles → ∞ √ ≈ × π s'affichent mal, mettez `ASC=1` en haut de
  `limites.py`.

## Syntaxe

`+ - * / ^ ( )`, multiplication implicite (`2x`, `3(x+1)`, `xsin(x)`),
`x^2` ou `x²`, `sqrt(x)` ou `√(x)`, `e^x` ou `exp(x)`, `ln(x)`, `sin`, `cos`,
`tan`, `abs`, `pi`.

Point : `2`, `-1/3`, `0.5`, `+inf`, `-inf`. Le côté se choisit ensuite
(EXE = les deux, 1 = droite, 2 = gauche).

## Méthodes

- Opérations sur les limites (somme, produit, quotient, composée, puissance).
- Fractions rationnelles exactes : factorisation par (x-a), étude du signe
  pour les formes k/0.
- Terme prépondérant et croissances comparées en ±∞ et en 0⁺.
- Quantité conjuguée.
- Valeur absolue.
- Limites usuelles : sin X/X, tan X/X, (e^X-1)/X, ln X/(X-1), (1-cos X)/X².
- Nombre dérivé.
- 0×∞ réécrit en quotient, ln a - ln b = ln(a/b), u^v = e^(v ln u).
- Théorèmes des gendarmes et de comparaison (sin, cos bornés).
- Limites à gauche et à droite.

## Limites connues

- Le point doit être rationnel ou ±∞ : `pi` n'est pas accepté comme point.
- Si aucune méthode ne s'applique, le programme le dit (« Je ne sais pas
  résoudre cette limite ») au lieu d'inventer un résultat.
- Le contrôle numérique final est seulement indicatif.

## Tests (sur ordinateur)

`python3 tests/test_limites.py` lance 39 cas.
