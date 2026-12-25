# Récapitulatif — Configurateur PC

Stack : backend FastAPI + SQLAlchemy + Postgres (Docker), frontend Next.js / React / TypeScript. Dépôt sur GitHub, développement sur la branche `beta` en versionnage `0.x`, `main`/`1.0` réservés à une version "phase 1" vraiment complète.

## Fait

### Logique de compatibilité (terminée)
Toutes les règles classiques d'un configurateur sont en place dans `frontend/app/page.tsx` :
- CPU ↔ carte mère : même socket.
- RAM ↔ carte mère : même type (DDR4/DDR5), avec support du double type côté frontend via `.split(",")` sur `ram_type`.
- Boîtier ↔ carte mère : format compatible (ATX/mATX/ITX), dans les deux sens.
- GPU ↔ boîtier : longueur de la carte vs longueur max supportée, avec anticipation ("look-ahead") vis-à-vis du PSU.
- PSU ↔ CPU + GPU : wattage suffisant, avec anticipation dans les deux sens (CPU seul sélectionné, GPU seul sélectionné).

Chaque relation a sa fonction "atomique" (`unequalSocket`, `unequalRamType`, `unequalFormat`, `aGpuTooLong`, `notEnoughWattage`), combinée dans des fonctions "agrégées" par champ (`isCpuDisabled`, `isMotherboardDisabled`, etc.) qui grisent les options incompatibles dans chaque menu déroulant.

### Système d'avertissements (terminé)
`warningSources` détecte quand une catégorie entière de composants devient totalement incompatible avec la config actuelle, et affiche un message du type *"Aucune option de type X n'est compatible avec ta configuration actuelle."*

### Backend — prix et images (terminé)
- Ajout des champs `price` (Float) et `image_url` (String) sur les 6 modèles (`Cpu`, `Motherboard`, `Ram`, `Gpu`, `Case`, `Psu`).
- `seed_data.py` rempli avec des prix réalistes (en euros) et des images placeholder (`placehold.co`) à remplacer plus tard par de vraies images produit.
- Base de données réinitialisée (`docker compose down -v && up -d`, puis `create_tables.py` et `seed_data.py`).

### Frontend — carte récap visuelle (en cours, grosse avancée)
- Mise en page à deux colonnes : menu de sélection à gauche (dropdowns, largeur réduite, textes centrés), carte récap à droite.
- `selectedComponents` : tableau `{ slug, label, component }` par catégorie (cpu, mb, ram, case, gpu, psu), qui permet d'afficher les 6 catégories même quand elles ne sont pas encore sélectionnées (état vide avec juste le nom de la catégorie, sinon prix + image).
- `trulySelectedComponents` : version filtrée (uniquement les composants réellement choisis), utilisée pour calculer `totalPrice` via `.reduce()`.
- Diagramme visuel façon "circuit imprimé" : boîtier en haut, carte mère au centre (hub), CPU puis GPU empilés en dessous, RAM à droite, alimentation à gauche — reliés par des traits SVG en chemins coudés (angles à 90° pour les connexions verticales, à 45° façon chanfrein pour les horizontales), avec jonctions arrondies.
- Chaque catégorie a sa couleur dédiée (style "coloré ludique") : boîtier ambre, carte mère violette, CPU bleu, GPU rouge, RAM verte, alimentation cyan.
- Grand encadré autour de la carte récap retiré à la demande (pas de "gros bloc", juste les cases colorées).

### Autres
- `IDEAS.md` créé à la racine du projet, avec deux sections d'idées long terme : la marketplace de monteurs PC, et une liste de pistes de différenciation (système de tiers de performance par étoiles, simulateur de FPS, guide de montage interactif, bouton "optimiser bons plans", alertes de prix sur la config entière, downgrade intelligent si budget dépassé, détection de packs/bundles, score "future-proof", détecteur d'arnaques via les avis).
- Question sur la proximité avec des sites comme mypcfly.com / PCPartPicker / fnkhardware : conclusion que le concept "configurateur + compatibilité + prix + alertes" est un standard du secteur (non protégeable en soi), le code, le design et le contenu du projet étant de toute façon propres et construits depuis zéro.

## À faire

### Court terme
- Ajuster finement le diagramme de la carte récap (espacement des coudes, tailles, retours visuels à prévoir une fois le rendu testé en conditions réelles).
- Finaliser le reste du style visuel (couleurs globales du site, typographie, éventuellement animations légères).
- Remplacer les images placeholder (`placehold.co`) par de vraies images produit.

### Dette technique connue
- `Motherboard.ram_type` est encore un champ string simple côté backend (jamais passé en valeurs séparées par virgule pour un vrai support dual DDR4/DDR5), alors que le frontend anticipe déjà ce format avec `.split(",")`. À revoir si une carte mère réellement bi-standard est ajoutée un jour.
- `check_ram_motherboard` dans `backend/compatibility.py` utilise encore une comparaison stricte `!=` au lieu du pattern `.split(",")` déjà utilisé côté frontend et dans `check_case_motherboard`.
- Le bouton "Vérifier la compatibilité" (`handleCheck`, état `result`) existe toujours dans le code mais n'est plus affiché dans l'interface depuis l'ajout du système de grisage en temps réel — à décider s'il faut le réintégrer, le nettoyer, ou le supprimer carrément.

### Fonctionnalités prévues (prochaines étapes du produit)
- Section "bons plans"/meilleures offres.
- Système d'alertes de prix.
- Algorithme de recommandation (phase 2, IA).
- Les idées de différenciation listées dans `IDEAS.md` (tiers de performance, simulateur FPS, guide de montage, optimisation de budget, détection de packs, score future-proof, détecteur d'arnaques).
- Idée très long terme : marketplace de monteurs PC (après la phase 2, pas une priorité actuelle).

### Versioning / publication
- Continuer en `0.x` sur la branche `beta`.
- Merger sur `main` sous le nom `1.0` une fois que la version est vraiment complète selon la vision initiale de la phase 1 (configurateur + prix + offres).
