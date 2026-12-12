# Plan éditorial : quatre sagas de dix chapitres

Rythme : un article par semaine, le lundi. Langue des articles : anglais. Auteur : Ivan Lilla.
Ossature de chaque chapitre : cas réel, ce qui marche, ce qui échoue, règle retenue, teaser du chapitre suivant.
Convention de fichier : `content/articles/<slug>.mdx` + couverture `public/articles/<slug>.svg`.

## Saga 1 : AI in Everyday Life (grand public)

| # | Date | Chapitre | Cas d'usage et règle visée |
|---|------|----------|----------------------------|
| 1 | 2026-11-19 (publié) | Searching Is Now a Conversation | Chercher en itérant. La première réponse est un brouillon. |
| 2 | 2026-11-23 (rédigé) | Writing Without Losing Your Voice | Emails et messages. Décider d'abord ce qu'on veut dire. |
| 3 | 2026-11-30 (rédigé) | Reading: Long Documents, Short Attention | Rapports, contrats, articles longs. Ce que l'IA résume ou rate, comment vérifier. |
| 4 | 2026-12-07 (rédigé) | Learning Something New in a Weekend | Tuteur, questions de test, exercices. Piège : l'illusion de comprendre. |
| 5 | 2026-12-14 (rédigé) | Deciding: Using AI as a Sparring Partner | Pré-mortem, avocat du diable. L'IA aide à peser, elle ne tranche pas. |
| 6 | 2026-12-21 | Planning the Week (and the Trip) | Organisation, voyages. Contraintes à donner, horaires et prix à revérifier. |
| 7 | 2026-12-28 | Numbers at Home: Budgets, Contracts, Taxes | Finances personnelles et paperasse, sans données sensibles. |
| 8 | 2027-01-04 | Health Questions: Informed, Not Diagnosed | Préparer un rendez-vous médical. Limites nettes et risques. |
| 9 | 2027-01-11 | Beyond Text: Photos, Voice and Screens | Photographier un problème, dicter, traduire en direct. |
| 10 | 2027-01-18 | What I Don't Delegate | Bilan, confidentialité, usages abandonnés, checklist des dix règles. |

Note : le chapitre 1 est sorti un jeudi ; le lundi commence au chapitre 2. Les chapitres 6 à 8 tombent pendant les fêtes et peuvent être décalés d'une semaine.

## Saga 2 : AI for Developers (technique, TypeScript en langage principal)

| # | Date | Chapitre | Contenu |
|---|------|----------|---------|
| 1 | 2027-01-25 | Anatomy of an LLM API Call | Tokens, contexte, température, streaming, latence, coût. Client minimal. |
| 2 | 2027-02-01 | Prompts as Code | Prompts versionnés et testables, sorties structurées (JSON Schema, Zod), retries. |
| 3 | 2027-02-08 | Tool Use: The Agent Loop by Hand | Appel de fonctions sans framework, gestion des erreurs d'outil. |
| 4 | 2027-02-15 | RAG, Revisited | Embeddings, chunking, recherche hybride, reranking. Suite de l'article RAG Python/Rust. |
| 5 | 2027-02-22 | Context Engineering | Quoi mettre dans le contexte. Cache de prompt, compaction, mémoire. |
| 6 | 2027-03-01 | Agents and MCP in Practice | Serveur MCP minimal, garde-fous, humain dans la boucle. |
| 7 | 2027-03-08 | Evals: Testing What You Can't Assert | Jeux de tests, régression, juge LLM et ses biais. |
| 8 | 2027-03-15 | Security: Injection, Secrets, Leaks | Injection de prompt, fuite de données, clés, bac à sable. |
| 9 | 2027-03-22 | Cost, Latency, Observability | Traces, budgets de tokens, limitation de débit, repli entre modèles. |
| 10 | 2027-03-29 | Capstone: Rebuilding the Site's Chat | Reconstruction de `app/api/chat/route.ts` avec les neuf chapitres. |

Réserves : vérifier noms de modèles, tarifs et limites dans la documentation officielle à chaque rédaction ; lire le code du chat avant d'annoncer le chapitre 10.

## Saga 3 : Security for Developers (cybersécurité, très technique)

| # | Date | Chapitre | Contenu |
|---|------|----------|---------|
| 1 | 2027-04-05 | Threat Modeling a Real App | DFD, STRIDE, arbres d'attaque, appliqués à une app Next.js. |
| 2 | 2027-04-12 | Web Vulnerabilities, Hands-On | OWASP Top 10 sur laboratoire local : exploitation puis correctif. |
| 3 | 2027-04-19 | Authentication Done Right | Argon2, sessions, OAuth 2.0 / OIDC, pièges JWT, passkeys. |
| 4 | 2027-04-26 | Cryptography for Engineers | TLS, AEAD, dérivation et rotation de clés, erreurs d'usage. |
| 5 | 2027-05-03 | Supply Chain Security | npm/pnpm, lockfiles, SBOM, SLSA, typosquatting, overrides pnpm du dépôt. |
| 6 | 2027-05-10 | Secrets and CI/CD Hardening | Secrets dans git, jetons OIDC, GitHub Actions, permissions minimales. |
| 7 | 2027-05-17 | Hardening a Linux Server and Its Containers | SSH, pare-feu, nginx, CSP, fail2ban, Docker non root. |
| 8 | 2027-05-24 | Memory Safety and Fuzzing | Failles mémoire, Rust, `cargo-fuzz`, lien avec le profileur Rust. |
| 9 | 2027-05-31 | Detection and Logging | Journalisation, corrélation, règles Sigma, détection sur son propre laboratoire. |
| 10 | 2027-06-07 | Incident Response, Attack and Defend | Playbook, preuves, post-mortem, laboratoire attaque et défense de bout en bout. |

Cadre : démonstrations offensives uniquement sur un laboratoire local appartenant à l'auteur (Juice Shop, DVWA dans Docker), jamais sur des cibles réelles ; chaque exploitation est accompagnée de sa détection et de son correctif ; pas de code d'attaque prêt à l'emploi ; divulgation responsable pour toute faille réelle ; chaque fait sur un incident public est vérifié dans une source citable. Renvois croisés avec les chapitres 8 et 9 de la saga 2 plutôt que répétition.

## Saga 4 : Knowledge for LLMs: RAG, CAG and KAG (technique, comparaison sur un corpus commun)

Fil rouge : un petit corpus public et synthétique (aucun document client), un jeu fixe de questions (factuelles, multi-sauts, globales, pièges), et les trois approches mesurées sur ce même banc d'essai. Langage principal : Python pour les expériences, TypeScript pour les passages d'intégration (voir saga 2). Pas de chiffres de performance inventés : seuls les résultats mesurés sur le banc d'essai sont publiés, avec leur protocole.

| # | Date | Chapitre | Contenu |
|---|------|----------|---------|
| 1 | 2027-06-14 | Three Ways to Give a Model Knowledge | Carte RAG, CAG, KAG : ce que chacune ajoute au modèle. Présentation du corpus et des questions de test. |
| 2 | 2027-06-21 | RAG Baseline: Chunk, Embed, Retrieve, Generate | Pipeline minimal de bout en bout et premières mesures. Renvoi à l'article RAG Python/Rust. |
| 3 | 2027-06-28 | Making RAG Work | Chunking, recherche hybride, reranking, réécriture de requête. Renvoi à saga 2 ch. 4 plutôt que répétition. |
| 4 | 2027-07-05 | Evaluating RAG | Jeu de référence, recall@k, MRR, fidélité aux sources, justesse de la réponse. Séparer l'échec de recherche de l'échec de génération. |
| 5 | 2027-07-12 | Where RAG Breaks | Questions multi-sauts, questions globales, agrégation, index périmé, droits d'accès. Motive CAG et KAG. |
| 6 | 2027-07-19 | CAG: Cache-Augmented Generation | Précharger la connaissance dans le contexte et le cache. Quand le corpus tient, gain de latence et de simplicité. |
| 7 | 2027-07-26 | CAG in Practice | Limites de contexte, dégradation sur contexte long, invalidation du cache, calcul de coût. Arbre de décision RAG ou CAG. |
| 8 | 2027-08-02 | KAG: Knowledge Graphs Meet Generation | Entités, relations, schéma, raisonnement logique ; différence avec GraphRAG ; ce que le graphe apporte aux questions multi-sauts. |
| 9 | 2027-08-09 | Building a Small KAG Pipeline | Extraction d'entités et de relations, stockage du graphe, requêtes multi-sauts, coût et fragilité de la construction. |
| 10 | 2027-08-16 | Choosing and Combining | Banc d'essai comparatif des trois approches, architectures hybrides, sécurité (injection via documents récupérés, droits), checklist de production. |

Réserves : les sigles et les approches ne sont pas figés. CAG (Cache-Augmented Generation) et KAG (Knowledge Augmented Generation, framework open source associé à OpenSPG) sont à vérifier dans les articles et dépôts d'origine avant de rédiger les chapitres 6 à 9 ; KAG est parfois employé de façon plus large pour tout enrichissement par graphe de connaissances, le chapitre 8 doit dire laquelle des deux acceptions il traite. Vérifier aussi noms de modèles, tailles de contexte, tarifs et mécanismes de cache dans la documentation officielle à chaque rédaction. Renvois croisés : saga 2 ch. 4 (RAG), ch. 5 (contexte et cache de prompt), ch. 7 (évaluation), ch. 8 (injection) ; article existant `rag-for-ai-python-rust`. Les chapitres 6 à 10 tombent en plein été et peuvent être décalés d'une semaine.

