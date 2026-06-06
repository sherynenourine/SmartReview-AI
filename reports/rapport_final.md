# Rapport final - SmartReview AI

## Résultats des tests

### Test 1

Avis :

> Je suis très déçu, ma commande est arrivée cassée.

Résultat :

- Sentiment : négatif
- Catégorie : livraison
- Confiance : élevée

Validation : conforme aux attentes.

### Test 2

Avis :

> Votre demande a été enregistrée.

Résultat :

- Sentiment : neutre
- Catégorie : administratif
- Confiance : moyenne

Validation : conforme aux attentes.

### Test 3

Avis :

> Pas mal du tout, je pensais être déçu.

Résultat :

- Sentiment : positif
- Catégorie : general
- Confiance : élevée

Validation : conforme aux attentes.

### Test 4

Avis :

> Super, encore une panne de l'application.

Résultat :

- Sentiment : négatif
- Catégorie : application
- Confiance : moyenne

Validation : conforme aux attentes.

## Analyse des résultats

Les règles mises en place permettent d'identifier correctement les cas simples de sentiments positifs, négatifs et neutres.

Le système gère également certains cas plus complexes :

- négation positive (« pas mal du tout ») ;
- opinion mixte ;
- sarcasme simple (« Super, encore une panne »).

Les catégories métiers sont également correctement détectées grâce à des règles de mots-clés.

## Limites observées

La solution repose uniquement sur des règles et des mots-clés.

Elle ne comprend pas réellement le langage naturel et peut échouer sur :

- des formulations plus complexes ;
- des synonymes non prévus ;
- du sarcasme plus subtil ;
- des phrases longues contenant plusieurs opinions.

## Pistes d'amélioration

Dans un projet réel, plusieurs améliorations seraient possibles :

- utilisation d'un modèle LLM (OpenAI, Claude, Mistral) ;
- ajout d'un système RAG ;
- apprentissage supervisé sur un corpus annoté ;
- enrichissement des catégories métiers ;
- amélioration de l'explication des prédictions.

## Conclusion

Le projet SmartReview AI démontre l'ensemble du pipeline étudié pendant le module NLP :

- préparation des données ;
- prétraitement ;
- vectorisation ;
- classification ;
- prompt engineering ;
- génération d'une réponse structurée.

La solution fournit une base fonctionnelle permettant d'analyser automatiquement des avis clients et de produire des recommandations exploitables.

## Tests réalisés

| Avis | Sentiment attendu | Sentiment obtenu | Correct |
|--------|--------|--------|--------|
| Je suis très déçu ma commande est arrivée cassée | négatif | négatif | ✅ |
| Votre demande a été enregistrée | neutre | neutre | ✅ |
| Pas mal du tout je pensais être déçu | positif | positif | ✅ |
| Super encore une panne de l'application | négatif | négatif | ✅ |
| Le produit est excellent et conforme à mes attentes | positif | positif | ✅ |
| Le service est correct mais sans plus | mitigé | mitigé | ✅ |
| Toujours pas reçu mon colis | négatif | négatif | ✅ |
| L'équipe a résolu mon problème rapidement | positif | positif | ✅ |

## Limites de la solution

Cette application repose principalement sur des règles et mots-clés.

Certaines situations restent difficiles :

- sarcasme complexe ;
- double négation ;
- phrases longues ;
- ironie implicite ;
- contexte métier spécifique ;
- vocabulaire inconnu.

Exemple :

"Formidable, encore une livraison ratée."

Le mot "formidable" est positif alors que le sens global est négatif.

L'application ne comprend pas réellement le langage naturel mais applique des règles de détection.

## 10. Améliorations possibles

Plusieurs améliorations ont été ajoutées à l’application afin de dépasser la version minimale du projet.

### Améliorations déjà intégrées

L’application propose désormais un historique des analyses dans le fichier `data/resultats_analyses.csv`. Cela permet de conserver une trace des avis analysés, du sentiment obtenu, de la catégorie détectée, du niveau de confiance et de l’action recommandée.

Un export CSV est également disponible depuis l’interface. L’utilisateur peut ainsi récupérer les résultats des tests ou l’historique des analyses pour les exploiter dans un tableur ou un outil de reporting.

Une visualisation simple des sentiments, des catégories et des niveaux de confiance a été ajoutée. Elle permet d’obtenir une première lecture globale des avis clients analysés.

Une validation humaine optionnelle a aussi été intégrée. Elle permet d’indiquer si le résultat semble correct, incorrect ou à vérifier. Cette fonctionnalité est importante car l’outil doit rester une aide à l’analyse et non remplacer totalement l’expertise humaine.

Enfin, une détection de priorité métier a été ajoutée. Les avis négatifs liés au paiement, au remboursement, à l’application ou à la livraison sont considérés comme prioritaires, car ils peuvent nécessiter une intervention rapide.

### Améliorations futures

Dans une version plus avancée, l’application pourrait utiliser un véritable appel API à un modèle génératif comme OpenAI, Mistral ou Claude. Cela permettrait de produire des analyses plus fines, moins dépendantes des mots-clés et plus adaptées aux formulations complexes.

Il serait aussi intéressant de comparer plusieurs prompts afin d’évaluer lequel fournit les réponses les plus précises et les plus stables. Cette comparaison permettrait d’améliorer le prompt engineering et de mieux contrôler le format JSON retourné.

Une autre amélioration possible serait l’ajout d’une anonymisation automatique des données. Avant d’envoyer un avis client à une IA, il faudrait supprimer ou masquer les informations personnelles comme les noms, emails, numéros de téléphone ou adresses.

Enfin, l’application pourrait être connectée à une base de données afin de stocker durablement les avis, les analyses, les validations humaines et les statistiques. Cela permettrait de construire un véritable outil métier d’aide à la décision.