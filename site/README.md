Site Les Mésanges — instructions

Ce répertoire /site contient une version minimale du site statique (HTML/CSS/JS) qui sert de preuve de concept.

Pages:
- /site/index.html — page d'accueil + lecteur PDF
- /site/chapters.html — liste des trois parties
- /site/references.html — page index des références (placeholder)
- /site/people.html — page index des intervenants (placeholder)

Fonctionnement:
- Les PDFs (trois parties) sont lus directement depuis le dépôt (raw.githubusercontent.com). Le lecteur charge les PDF sélectionnés dans un iframe.
- Les fichiers DOCX originaux restent à la racine et sont référencés pour édition.

Prochaines étapes recommandées:
- Si tu veux que le texte soit "natif" au site (Markdown), je peux convertir les DOCX → Markdown (pandoc) et importer chaque chapitre dans /site/content/book/*.md
- Extraire et structurer les références (JSON/YAML) à partir des DOCX
- Ajouter recherche full‑text côté client (FlexSearch) ou via MERLIN (FastAPI)
- Générer PDF export optimisé et bouton d'impression

Déploiement rapide:
- Tu peux servir /site localement avec un serveur statique, par ex:
  npx serve site
  or
  python -m http.server --directory site 8000

Souhaites‑tu que je:
- A) Convertisse les DOCX en Markdown et les importe maintenant ?
- B) Extrait les références et génère un index JSON ?
- C) Laisse tel quel et j'ouvre une PR contenant ce scaffold ?

Réponds simplement A, B ou C (ou détaille) et je continue.
