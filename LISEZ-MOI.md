# Site Or3L : référencement (SEO)

Adresse de référence : **https://or3l-lab.github.io/** (sans `www` : GitHub Pages ne sert pas de sous-domaine `www` sur `*.github.io`).
En cas de changement d'adresse (domaine personnalisé), remplacer `https://or3l-lab.github.io` partout : balises `canonical`, `hreflang`, `og:url`, JSON-LD, `sitemap.xml`, `robots.txt` et la constante `SITE` de `tools/build_articles.py`.

## Ce qui est en place

| Élément | Où |
| --- | --- |
| `robots.txt` | racine : tout est indexable, sauf les sources (`/tools/`, `/content/`) et les fichiers techniques ; indique le plan du site |
| `sitemap.xml` | racine : toutes les pages FR/EN avec `hreflang` (`fr`, `en`, `x-default` = version française) ; le bloc des articles est régénéré par `tools/build_articles.py` |
| Titre et description | chaque page : titre ≤ 65 caractères terminé par « — Or3L », description de 70 à 160 caractères, reprises en `og:title` / `og:description` |
| Canonique et langues | chaque page : `<link rel="canonical">` et `<link rel="alternate" hreflang>` vers la version FR/EN |
| Données structurées (JSON-LD) | accueil : `Person` (`@id` `…/#or3l`), `WebSite` (`…/#site`) et `ProfilePage` ; projets : `CreativeWork` ; listes : `CollectionPage` ; parcours et CV : `ProfilePage` ; compétence : `WebPage` ; articles : `BlogPosting` ; toutes ces pages ont un fil d'Ariane `BreadcrumbList` |
| Page 404 | `noindex` |

## Ajouter ou modifier une page

- Pages écrites à la main (projets, compétences, parcours, CV) : garder les mêmes balises que les pages voisines (titre, description, `og:*`, canonique, `hreflang`, JSON-LD), ajouter la page **et** sa traduction dans `sitemap.xml` avec les trois liens `hreflang` (`fr`, `en`, `x-default`).
- Articles : voir `content/articles/LISEZ-MOI.md` ; tout est généré (champs facultatifs `seo_title` et `description`).
- Vérifier le JSON-LD avec le [test des résultats enrichis](https://search.google.com/test/rich-results) ou le [validateur Schema.org](https://validator.schema.org/).

## Déclarer le site aux moteurs de recherche

### Google Search Console

1. Ouvrir <https://search.google.com/search-console> et ajouter une propriété de type **Préfixe de l'URL** : `https://or3l-lab.github.io/` (le type « Domaine » est impossible sur `github.io`).
2. Choisir la méthode **Balise HTML** : Google fournit une ligne du type
   `<meta name="google-site-verification" content="CODE">`.
3. Coller cette ligne dans le `<head>` de `index.html`, juste après `<meta name="color-scheme" …>`, puis publier (`git push`). Ne pas la retirer ensuite : la vérification est contrôlée régulièrement.
4. Cliquer sur **Valider** dans Search Console.
5. Menu **Sitemaps** : soumettre `sitemap.xml`.
6. Menu **Inspection de l'URL** : demander l'indexation de l'accueil et des pages principales.

Variante : télécharger le fichier `googleXXXX.html` proposé par Google et le déposer à la racine du dépôt.

### Bing Webmaster Tools (et moteurs partenaires)

1. Ouvrir <https://www.bing.com/webmasters>.
2. Choisir **Importer depuis Google Search Console** (le plus simple), ou ajouter le site et utiliser la balise `<meta name="msvalidate.01" content="CODE">` placée comme ci-dessus.
3. Soumettre `https://or3l-lab.github.io/sitemap.xml`.
