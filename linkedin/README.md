# LinkedIn · file de republication (pour Muse)

Tout ce qui est déjà sorti sur Instagram / TikTok, prêt à reposter sur LinkedIn.
Fichier : [`queue.json`](queue.json), trié du plus ancien au plus récent.

Chaque post : `n` (numéro), `type` (video / carrousel / image), `media` (liens publics directs), `texte_linkedin` (texte déjà adapté : « link in bio » → koh-nomad.app, 3-4 hashtags max).

## Routine Muse (chaque jour ouvré)

1. Lire dans `docs/equipe-ia/journal-muse.md` (repo koh-nomad) le dernier « LinkedIn #n » posté.
2. Poster le suivant (#n+1) : télécharger le ou les médias, coller `texte_linkedin` tel quel.
   - carrousel : toutes les images dans l'ordre (ou en document PDF si possible).
   - video : la vidéo (format vertical accepté).
3. Rythme : **1 post par jour**, du lundi au vendredi, entre 8 h et 10 h (heure de Bangkok/Phnom Penh). Pas le week-end.
4. Écrire dans `journal-muse.md` : `LinkedIn #n · date · lien du post`.
5. Sauter un post s'il parle d'une promo terminée (Black Friday, Cyber Monday, « Christmas in X days »…) ou d'une date passée : noter `LinkedIn #n · sauté (promo finie)`.

## Posts datés (dès le #172)

À partir du #172, chaque post a un champ `date` : le poster CE jour-là à l'heure du champ `heure` (Bangkok), même s'il en reste d'anciens non postés. Plusieurs posts le même jour = tous, chacun à son heure. Janvier est rempli jusqu'au 31/01 ; Claude ajoute la suite à chaque nouveau lot du calendrier.

## Règles

- Rien d'autre que ces textes ; ne pas inventer de chiffres ni de promos.
- Identité publique : « Tania », jamais de photo d'elle, jamais d'enfant.
- Réponses aux commentaires : courtes, en anglais, renvoyer vers koh-nomad.app.
- Nouveaux posts Instagram : Claude ajoute la suite à `queue.json` quand Tania le demande.
