# -*- coding: utf-8 -*-
"""Contenu des pages Guides parents et Aide élèves (généré par tools/build_guides.py).

Règles de rédaction :
- pyramide inversée : l'essentiel d'abord (encadré « L'essentiel »), puis le détail ;
- chaque chiffre et chaque citation a une source vérifiable listée en bas de page ;
- pas de chiffre inventé ; en cas de doute, on n'écrit pas ;
- tutoiement pour les élèves, vouvoiement pour les parents.
"""

UPDATED = '2026-11-13'
UPDATED_FR = '13 novembre 2026'

# ── Sources partagées (vérifiées le 13/11/2026) ──────────────────────
S = {
    'devoirs1956': ("Circonscription d'Oullins (académie de Lyon) — Historique de la suppression des devoirs à la maison (arrêté du 23 novembre 1956, circulaire du 29 décembre 1956, circulaire de 1994)",
                    'https://inspection-oullins.circo.ac-lyon.fr/spip/IMG/article_PDF/SUPPRESSION-DES-DEVOIRS-A-LA-MAISON_a76.pdf'),
    'devoirsfaits': ("Ministère de l'Éducation nationale — Devoirs faits : un temps d'étude accompagnée pour réaliser les devoirs",
                     'https://www.education.gouv.fr/devoirs-faits-un-temps-d-etude-accompagnee-pour-realiser-les-devoirs-7337'),
    'bo2023': ("Bulletin officiel n° 16 du 20 avril 2023 — Devoirs faits rendu obligatoire pour tous les élèves de 6e",
               'https://www.education.gouv.fr/bo/2023/Hebdo16/MENE2302487N'),
    'eduscoldf': ("Éduscol — Devoirs faits, un temps dédié pour accompagner les collégiens",
                  'https://eduscol.education.gouv.fr/5511/devoirs-faits-un-temps-dedie-pour-accompagner-les-collegiens-dans-la-realisation-de-leurs-devoirs'),
    'pisa': ("DEPP — PISA 2022 : la France ne fait pas exception à la baisse généralisée des performances en culture mathématique",
             'https://www.education.gouv.fr/depp/pisa-2022-la-france-ne-fait-pas-exception-la-baisse-generalisee-des-performances-en-culture-380205'),
    'sommeil': ("Ministère de l'Éducation nationale, La Mallette des parents — Le sommeil (durées recommandées, d'après la revue Sleep Health)",
                'https://mallettedesparents.education.gouv.fr/print/pdf/node/181'),
    'dunlosky': ("Dunlosky J. et al. (2013), « Improving Students' Learning With Effective Learning Techniques », Psychological Science in the Public Interest, 14(1)",
                 'https://journals.sagepub.com/doi/10.1177/1529100612453266'),
    'mallette': ("Ministère de l'Éducation nationale — La Mallette des parents",
                 'https://mallettedesparents.education.gouv.fr/'),
    'roediger': ("Roediger H. L. & Karpicke J. D. (2006), « Test-Enhanced Learning », Psychological Science, 17(3) — communiqué de l'université Washington de Saint-Louis",
                 'https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying-research-shows/'),
    'cooper': ("Cooper H., Robinson J. C. & Patall E. A. (2006), « Does Homework Improve Academic Achievement? », Review of Educational Research, 76(1) — présentation par l'université Duke",
               'https://today.duke.edu/2006/03/homework.html'),
    'dehaene': ("Stanislas Dehaene (2018), Apprendre ! Les talents du cerveau, le défi des machines, Odile Jacob",
                'https://www.odilejacob.fr/catalogue/sciences/neurosciences/apprendre-_9782738145420.php'),
    'programmes': ("Éduscol — Programmes et ressources de l'école et du collège",
                   'https://eduscol.education.gouv.fr/'),
    'sp_ief': ("Service Public — Instruction dans la famille (fiche vérifiée le 30 janvier 2026)",
               'https://www.service-public.gouv.fr/particuliers/vosdroits/F23429'),
    'cned_ief': ("Cned — Tout savoir sur l'instruction en famille avec le Cned",
                 'https://www.cned.fr/l-actualite-de-la-formation/tout-savoir-sur-linstruction-en-famille-avec-le-cned'),
    'cned_mode': ("Cned — École primaire, collège et lycée au Cned : le mode d'emploi",
                  'https://www.cned.fr/l-actualite-de-la-formation/ecole-primaire-college-et-lycee-au-cned-le-mode-d-emploi'),
    'cned_oblig': ("Cned — Informations sur l'obligation scolaire",
                   'https://www.cned.fr/l-actualite-de-la-formation/informations-sur-lobligation-scolaire'),
    'prog_c3': ("Ministère de l'Éducation nationale — Programme de mathématiques pour le cycle 3 (annexe de l'arrêté du 10 avril 2025, Bulletin officiel n° 16 du 17 avril 2025)",
                'https://www.education.gouv.fr/sites/default/files/ensel620_annexe2-v2.pdf'),
    'bordeaux_c3': ("Académie de Bordeaux — Le programme de cycle 3 à partir de 2025",
                    'https://ent2d.ac-bordeaux.fr/disciplines/mathematiques/le-programme-de-cycle-3-a-partir-de-2025/'),
    'eval_cm2_dec': ("Éduscol — Évaluations nationales de début de CM2, fiche d'intervention mathématiques « Comparer des nombres décimaux » (août 2026)",
                     'https://eduscol.education.gouv.fr/sites/default/files/document/2026evaluationdebutcm2mathematiquesficheinterventioncomparernombresdecimaux-129472.pdf'),
    'sp_inscr_elem': ("Service Public — Inscrire son enfant à l'école primaire (élémentaire) (fiche vérifiée le 19 novembre 2026)",
                      'https://www.service-public.gouv.fr/particuliers/vosdroits/F1865'),
    'sp_inscr_mat': ("Service Public — Inscription à l'école maternelle (fiche vérifiée le 6 novembre 2025)",
                     'https://www.service-public.gouv.fr/particuliers/vosdroits/F1864'),
    'sp_primaire': ("Service Public — École primaire (maternelle et élémentaire)",
                    'https://www.service-public.gouv.fr/particuliers/vosdroits/F24490'),
    'eduscol_elem': ("Éduscol — L'école élémentaire (février 2026)",
                     'https://eduscol.education.gouv.fr/5229/l-ecole-elementaire'),
    'eduscol_cal': ("Éduscol — Calendrier de la mise en œuvre des nouveaux programmes, par cycle et par classe (juillet 2026)",
                    'https://eduscol.education.gouv.fr/sites/default/files/document/calendriernouveauxprogrammes-129025.pdf'),
    'decret_cycles': ("Journal officiel du 28 juillet 2013 — Décret n° 2013-682 du 24 juillet 2013 relatif aux cycles d'enseignement à l'école primaire et au collège (copie de la circonscription de L'Arbresle, académie de Lyon)",
                      'https://ien-arbresle.circo.ac-lyon.fr/spip/IMG/pdf/cyclesJO.pdf'),
    'onisep_dnb': ("Onisep — Le diplôme national du brevet (session 2026)",
                   'https://www.onisep.fr/orientation/le-college/le-diplome-national-du-brevet'),
    'prog_c2_fr': ("Ministère de l'Éducation nationale — Programme de français du cycle 2 (annexe de l'arrêté du 22 octobre 2024, Bulletin officiel n° 41 du 31 octobre 2024)",
                   'https://education.gouv.fr/sites/default/files/ensel135_annexe3.pdf'),
    'prog_c3_fr': ("Ministère de l'Éducation nationale — Programme de français pour le cycle 3 (annexe de l'arrêté du 10 avril 2025, Bulletin officiel n° 16 du 17 avril 2025)",
                   'https://www.education.gouv.fr/sites/default/files/ensel620_annexe1.pdf'),
    'eval_cm2_conj': ("Éduscol — Évaluations nationales de début de CM2, fiche d'intervention français « Mémoriser les temps de conjugaison » (septembre 2026)",
                      'https://eduscol.education.gouv.fr/sites/default/files/document/2026evaluationdebutcm2francaismemorisertempsconjugaison-130027.pdf'),
    'oqlf_aux': ("Office québécois de la langue française, Banque de dépannage linguistique — AVOIR et ÊTRE : auxiliaires essentiels à la conjugaison",
                 'https://vitrinelinguistique.oqlf.gouv.qc.ca/24224/la-grammaire/le-verbe/auxiliaires/emploi-des-auxiliaires-avoir-et-etre'),
    'pap2027': ("Projet annuel de performances « Enseignement scolaire », annexe au projet de loi de finances pour 2027 (document publié par l'Assemblée nationale)",
                'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128234/file/PAP%202027%20-%20Enseignement%20scolaire.pdf'),
    'ih2ef_college': ("IH2EF (ministère de l'Éducation nationale) — Dispositifs pédagogiques concernant les collégiens (mis à jour le 4 novembre 2026)",
                      'https://www.ih2ef.gouv.fr/dispositifs-pedagogiques-concernant-les-collegiens'),
    'ih2ef_accomp': ("IH2EF (ministère de l'Éducation nationale) — Accompagnement pédagogique et redoublement des écoliers, collégiens et lycéens (décret n° 2024-228 du 16 mars 2024)",
                     'https://www.ih2ef.gouv.fr/accompagnement-pedagogique-et-redoublement-des-ecoliers-collegiens-et-lyceens'),
    'sp_decrochage': ("Service Public — Que peut faire un jeune de moins de 16 ans en décrochage scolaire ? (Devoirs faits, PPRE, tutorat ; fiche vérifiée le 5 décembre 2025)",
                      'https://www.service-public.gouv.fr/particuliers/vosdroits/F229'),
    'sp_devoirs_prim': ("Service Public — Peut-on donner à un élève du primaire des devoirs à faire à la maison ? (fiche vérifiée le 30 octobre 2026)",
                        'https://www.service-public.gouv.fr/particuliers/vosdroits/F21842'),
    'sp_vacances': ("Service Public — Vacances apprenantes, le dispositif qui mêle activités et apprentissage (25 mars 2025)",
                    'https://www.service-public.gouv.fr/particuliers/actualites/A16527'),
    'lyon_aireper': ("Académie de Lyon, Maths+ Rhône (référents mathématiques de circonscription) — Aire et périmètre : des concepts à construire sur le long terme",
                     'https://maths-plus.edu69.ac-lyon.fr/wp-content/uploads/sites/92/2022/07/Mot-du-chercheur-aire-et-perimetre.pdf'),
    'depp_fluence': ("DEPP — Note d'information n° 26.31 (juillet 2026) : Fluence de lecture, une dynamique d'apprentissage plus forte à l'école qu'au collège",
                     'https://www.education.gouv.fr/sites/default/files/document/deppni-2026-31fluence-de-lecturepdf-518870.pdf'),
    'onisep_rased': ("Onisep — Le Rased (réseau d'aides spécialisées aux élèves en difficulté) (22 juin 2026)",
                     'https://www.onisep.fr/inclusion-et-handicap/qui-peut-vous-aider/le-rased-reseau-d-aides-specialisees-aux-eleves-en-difficulte'),
    'sp_sante_prim': ("Service Public — Santé à l'école primaire (maternelle ou élémentaire) (fiche vérifiée le 15 octobre 2026)",
                      'https://www.service-public.gouv.fr/particuliers/vosdroits/F1879'),
    'sp_examens': ("Service Public — Visites médicales de l'enfant : examens obligatoires, à 6 ans et plus (fiche vérifiée le 29 juillet 2026)",
                   'https://www.service-public.gouv.fr/particuliers/vosdroits/F35490/1'),
    'oqlf_ce_se': ("Office québécois de la langue française, Banque de dépannage linguistique — Les homophones ce et se",
                   'https://vitrinelinguistique.oqlf.gouv.qc.ca/22440/la-grammaire/les-homophones-grammaticaux/les-homophones-ce-et-se'),
    'oqlf_cest_sest': ("Office québécois de la langue française, Banque de dépannage linguistique — Les homophones c'est et s'est",
                       'https://vitrinelinguistique.oqlf.gouv.qc.ca/22602/la-grammaire/les-homophones-grammaticaux/les-homophones-cest-et-sest'),
}

def stat(big, text, src):
    return f'<div class="g-stat"><b>{big}</b><span>{text}<small>Source : {src}</small></span></div>'

def quote(text, cite):
    return f'<blockquote class="g-quote">« {text} »<cite>— {cite}</cite></blockquote>'

ARTICLES = []

# ════════════════════════════════════════════════════════════════════
# CLUSTER PARENTS — ACCOMPAGNER LES DEVOIRS
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='aider-son-enfant-a-faire-ses-devoirs', hub='parents', pillar=True, icon='🧭',
    kicker='Guide parents · Devoirs',
    title="Aider son enfant à faire ses devoirs : le guide complet (CP à la 3e)",
    seo_title="Aider son enfant à faire ses devoirs (CP à 3e)",
    description="Aider son enfant à faire ses devoirs sans conflit : rôle du parent, routine, durée selon l'âge, méthode, blocages. Conseils sourcés et fiches gratuites.",
    intro="Votre rôle n'est pas de refaire la classe, mais d'installer un cadre calme et régulier. Voici ce qui marche vraiment, ce que disent les textes officiels et la recherche, et des outils gratuits pour démarrer ce soir.",
    minutes=8,
    tldr=[
        "Votre rôle : un <strong>cadre</strong> (lieu, horaire, durée), de l'<strong>encouragement</strong> et des <strong>questions</strong>, pas les réponses.",
        "En primaire, les devoirs <strong>écrits</strong> à la maison sont interdits depuis 1956 : le soir, c'est surtout lire et apprendre ses leçons.",
        "Au collège, l'étude gratuite <strong>Devoirs faits</strong> existe dans les collèges publics ; elle est obligatoire en 6e depuis 2023.",
        "La méthode la plus efficace pour retenir : <strong>se tester</strong> plutôt que relire, et réviser en plusieurs petites séances.",
        "Si votre enfant bloque, on fait une pause, on découpe la tâche et on en parle à l'enseignant.",
    ],
    body=f"""
<h2>Quel est le vrai rôle d'un parent pendant les devoirs ?</h2>
<p>Le parent n'est pas un second professeur. Votre enfant a déjà un enseignant qui explique les notions. À la maison, ce qui l'aide le plus, c'est :</p>
<ul>
<li><strong>un cadre stable</strong> : toujours le même moment, le même endroit calme, sans écran allumé ;</li>
<li><strong>de l'intérêt</strong> : « Qu'as-tu appris aujourd'hui ? », « Explique-moi comment tu as fait » ;</li>
<li><strong>des questions plutôt que des réponses</strong> : « Que dit la consigne ? », « Où peux-tu trouver l'aide dans ta leçon ? » ;</li>
<li><strong>de la régularité</strong> : 15 minutes chaque soir valent mieux qu'une heure la veille du contrôle.</li>
</ul>
<p>Le neuroscientifique Stanislas Dehaene résume l'apprentissage en quatre « piliers » : l'<strong>attention</strong>, l'<strong>engagement actif</strong>, le <strong>retour sur l'erreur</strong> et la <strong>consolidation</strong> (notamment par le sommeil). Un bon accompagnement à la maison nourrit ces quatre piliers : peu de distractions, un enfant qui fait lui-même, des erreurs corrigées sans drame, et des révisions courtes et répétées.</p>

<h2>Ce que disent les règles officielles sur les devoirs</h2>
<h3>À l'école primaire (CP au CM2)</h3>
<p>C'est souvent une surprise pour les parents : les devoirs <strong>écrits</strong> à la maison sont interdits à l'école élémentaire depuis 1956. La circulaire du 29 décembre 1956 précise :</p>
{quote("Aucun devoir écrit, soit obligatoire, soit facultatif, ne sera demandé aux élèves hors de la classe.", "Circulaire du 29 décembre 1956, citée par la circonscription d'Oullins (académie de Lyon)")}
<p>Cette règle a été étendue au CP en 1964, puis reprise par la circulaire du 6 septembre 1994 : le travail du soir se limite à un <strong>travail oral</strong> ou à des <strong>leçons à apprendre</strong>. Dans la pratique, le soir, votre enfant lit, récite, révise ses mots ou ses tables. C'est précisément là que des exercices courts et corrigés tout de suite, comme ceux d'École Facile, sont utiles.</p>
<h3>Au collège (6e à 3e)</h3>
<p>Les devoirs écrits existent au collège. Pour que tous les élèves puissent les faire dans de bonnes conditions, le ministère a créé en 2017 <strong>Devoirs faits</strong>, un temps d'étude accompagnée et gratuit au collège.</p>
{stat("6e", "Depuis la rentrée 2023, Devoirs faits est obligatoire pour tous les élèves de 6e. Il reste proposé, sur inscription, aux autres niveaux.", "Bulletin officiel n° 16 du 20 avril 2023")}
<p>Renseignez-vous auprès du collège (professeur principal ou vie scolaire) : c'est souvent la meilleure solution quand les devoirs deviennent une source de conflit à la maison.</p>

<h2>Combien de temps de devoirs selon l'âge ?</h2>
<p>Il n'existe pas de durée officielle en France. La recherche apporte un repère utile : la grande synthèse de Harris Cooper et de ses collègues (université Duke, 2006) montre que le lien entre devoirs et réussite est <strong>bien plus fort au collège et au lycée qu'à l'école primaire</strong>. Pour les plus jeunes, faire plus longtemps n'apporte pas grand-chose : mieux vaut court et régulier.</p>
<p>Nous détaillons des repères par classe dans notre article <a href="combien-de-temps-de-devoirs-par-age.html">Combien de temps de devoirs selon l'âge</a>.</p>

<h2>Une routine en 5 étapes qui évite les conflits</h2>
<ol class="g-steps">
<li><strong>Goûter et pause</strong> (15-30 min) : l'enfant sort d'une longue journée. On ne commence pas en rentrant.</li>
<li><strong>On regarde l'agenda ensemble</strong> : qu'y a-t-il pour demain ? pour la semaine ? On commence par le plus difficile.</li>
<li><strong>L'enfant travaille seul</strong>, vous restez disponible à proximité. Vous intervenez à sa demande.</li>
<li><strong>On vérifie par des questions</strong> : « Récite-moi », « Montre-moi un exemple », « Fais-en un sans regarder ».</li>
<li><strong>On termine sur une réussite</strong> : un exercice réussi, un mot d'encouragement précis (« Tu as bien relu la consigne »).</li>
</ol>
<p>Pour vous aider, téléchargez notre <a href="ressources.html">planning de devoirs de la semaine et la checklist « Mes devoirs du soir »</a>, à imprimer gratuitement.</p>

<h2>Apprendre une leçon : la méthode qui marche</h2>
<p>Relire sa leçon trois fois donne une impression de maîtrise… qui s'efface vite. En 2006, les chercheurs Roediger et Karpicke ont comparé deux groupes d'étudiants : l'un relisait un texte, l'autre s'entraînait à le restituer de mémoire.</p>
{stat("61 % vs 40 %", "Une semaine plus tard, le groupe qui s'était testé retenait 61 % du texte, contre 40 % pour le groupe qui avait relu.", "Roediger &amp; Karpicke, Psychological Science, 2006")}
<p>Concrètement : on lit la leçon une fois, on cache, on essaie de la redire ou de refaire un exemple, puis on vérifie. Et on recommence le lendemain. Tout est expliqué pas à pas dans <a href="comment-apprendre-une-lecon.html">Comment apprendre une leçon efficacement</a>.</p>

<h2>Quand votre enfant dit « je n'y arrive pas »</h2>
<p>Pleurs, colère, « je suis nul » : c'est fréquent et ce n'est pas un échec de votre part. Trois réflexes : <strong>faire une pause</strong>, <strong>découper</strong> la tâche en une toute petite étape réussissable, et <strong>revenir à un exemple</strong> de la leçon. Si les blocages durent, parlez-en à l'enseignant. Notre article <a href="mon-enfant-n-y-arrive-pas.html">Mon enfant dit « je n'y arrive pas »</a> détaille quoi dire et quoi éviter.</p>

<h2>Le sommeil, premier allié des devoirs</h2>
<p>La consolidation des apprentissages se fait en grande partie pendant le sommeil. Le ministère de l'Éducation nationale (La Mallette des parents) indique qu'<strong>entre 6 et 13 ans, un enfant a besoin de 9 à 11 heures de sommeil</strong> ; un coucher régulier aide à les atteindre. Des devoirs qui débordent tard le soir sont donc contre-productifs.</p>
""",
    faq=[
        ("Dois-je corriger les devoirs de mon enfant ?", "Pas systématiquement. L'enseignant a besoin de voir les vraies erreurs pour adapter son aide. Posez plutôt des questions qui poussent votre enfant à se relire : « Es-tu sûr de ce résultat ? Comment peux-tu vérifier ? »"),
        ("Mon enfant de CE1 a des exercices écrits à faire, est-ce normal ?", "Officiellement, les devoirs écrits à la maison ne doivent pas être donnés à l'école élémentaire (circulaires de 1956, 1964 et 1994). Dans les faits, certaines classes donnent de petits exercices. Si cela pose problème, parlez-en calmement avec l'enseignant."),
        ("Je ne comprends pas moi-même la leçon (maths de 4e, anglais…), comment l'aider ?", "Vous n'avez pas besoin de tout savoir. Demandez à votre enfant de vous expliquer la leçon : expliquer est une excellente façon d'apprendre. Au collège, orientez-le vers Devoirs faits, et utilisez les leçons et exercices corrigés d'École Facile."),
        ("Combien de temps doivent durer les devoirs en primaire ?", "Il n'y a pas de durée officielle. En pratique, 10 à 15 minutes en CP, 15 à 20 minutes en CE1-CE2 et 20 à 30 minutes en CM1-CM2 suffisent largement, dès lors que c'est régulier."),
    ],
    cta=[('motiver-son-enfant-pour-les-devoirs.html', 'Motiver son enfant', '7 leviers concrets'),
         ('ressources.html', 'Ressources gratuites', 'Plannings, checklists, exercices à imprimer'),
         ('exercices-gratuits.html', 'Exercices gratuits', 'Du CP à la 3e, corrigés'),],
    sources=['devoirs1956', 'devoirsfaits', 'bo2023', 'cooper', 'roediger', 'dehaene', 'sommeil', 'mallette'],
))

ARTICLES.append(dict(
    slug='motiver-son-enfant-pour-les-devoirs', hub='parents', icon='🔥',
    kicker='Guide parents · Motivation',
    title="Comment motiver son enfant à faire ses devoirs : 7 leviers concrets",
    seo_title="Motiver son enfant à faire ses devoirs : 7 conseils",
    description="Votre enfant refuse ses devoirs ou traîne ? 7 leviers concrets pour le motiver sans crier : petits objectifs, choix, encouragements, routine.",
    intro="La motivation ne se commande pas, mais elle se cultive. Ces sept leviers reposent sur un principe simple : un enfant s'engage quand il se sent capable, un peu libre, et qu'il voit ses progrès.",
    minutes=6,
    tldr=[
        "Un enfant se motive quand il se sent <strong>capable</strong> : visez de petites réussites rapides.",
        "Donnez-lui des <strong>choix</strong> (ordre des exercices, lieu, pause) dans un cadre fixe.",
        "Félicitez l'<strong>effort et la stratégie</strong> (« tu as relu la consigne »), pas l'intelligence.",
        "Rendez les <strong>progrès visibles</strong> : tableau de réussites, séries, badges.",
        "Évitez le chantage et les récompenses matérielles systématiques.",
    ],
    body=f"""
<h2>Pourquoi mon enfant n'a-t-il pas envie de faire ses devoirs ?</h2>
<p>Avant de chercher « le truc », il vaut mieux comprendre la cause. Les plus fréquentes :</p>
<ul>
<li><strong>la fatigue</strong> : après 6 heures de classe, l'attention est épuisée ;</li>
<li><strong>le sentiment d'échec</strong> : « de toute façon, je n'y arrive pas » ;</li>
<li><strong>une tâche trop floue ou trop longue</strong> : « réviser le chapitre 3 » ne dit pas quoi faire ;</li>
<li><strong>la concurrence des écrans</strong>, bien plus gratifiants à court terme.</li>
</ul>
<p>Les leviers ci-dessous répondent chacun à une de ces causes.</p>

<h2>1. Commencer par une réussite facile</h2>
<p>Le premier exercice doit être réussi en moins de cinq minutes. Ce « démarrage » crée un élan. Sur École Facile, chaque page commence par des questions simples : c'est voulu.</p>

<h2>2. Découper en petites missions</h2>
<p>« Apprendre la leçon de géographie » devient : 1) lire le résumé, 2) cacher et redire les 3 mots clés, 3) répondre à 5 questions. Chaque mission terminée est cochée. Notre <a href="ressources.html">checklist « Mes devoirs du soir »</a> sert exactement à cela.</p>

<h2>3. Donner du choix dans un cadre fixe</h2>
<p>Le moment et la durée ne se négocient pas ; le reste, si. Votre enfant peut choisir par quoi il commence, s'il travaille à la table de la cuisine ou à son bureau, et quand il prend sa pause de 5 minutes. Se sentir un peu maître de son travail aide à s'engager davantage.</p>

<h2>4. Féliciter l'effort et la stratégie, pas le « talent »</h2>
<p>« Tu es trop fort ! » est agréable mais fragile : au premier échec, l'enfant en conclut qu'il n'est plus « fort ». Préférez des encouragements <strong>précis</strong> sur ce qu'il a fait :</p>
<ul>
<li>« Tu as relu la consigne avant de répondre, c'est pour ça que c'est juste. »</li>
<li>« Tu t'es trompé, tu as cherché pourquoi et tu as corrigé : c'est comme ça qu'on apprend. »</li>
</ul>
<p>Cela rejoint aussi l'idée, chère à Stanislas Dehaene, que le <strong>retour sur l'erreur</strong> est un moteur de l'apprentissage. L'erreur est une information, pas une faute.</p>

<h2>5. Rendre les progrès visibles</h2>
<p>Un enfant voit rarement qu'il progresse. Montrez-le-lui : un tableau de réussites sur le frigo, une série de jours d'affilée, les points et badges gagnés sur École Facile. Téléchargez notre <a href="ressources.html">tableau de motivation à imprimer</a>.</p>

<h2>6. Donner du sens</h2>
<p>Reliez les apprentissages à la vie : les fractions dans une recette, les durées pour savoir à quelle heure part le train, l'anglais dans une chanson qu'il aime. « À quoi ça sert ? » est une vraie question qui mérite une vraie réponse.</p>

<h2>7. Protéger le temps de devoirs des écrans</h2>
<p>Téléphone dans une autre pièce, télévision éteinte, tablette rangée. Et si possible, l'écran récréatif <strong>après</strong> les devoirs plutôt qu'avant.</p>

<div class="g-warn"><strong>À éviter :</strong> le chantage (« pas de foot si… »), les comparaisons avec les frères et sœurs, les récompenses matérielles à chaque séance. Elles peuvent marcher quelques jours, mais risquent, à la longue, de faire travailler l'enfant pour la récompense plutôt que pour apprendre.</div>

<h2>Et si rien ne marche ?</h2>
<p>Si le refus est massif et durable, il cache souvent une difficulté (lecture, attention, anxiété) ou de la fatigue. Parlez-en à l'enseignant, et si besoin au médecin traitant. Lisez aussi <a href="mon-enfant-n-y-arrive-pas.html">Mon enfant dit « je n'y arrive pas » : que faire ?</a></p>
""",
    faq=[
        ("Faut-il récompenser son enfant quand il fait ses devoirs ?", "Les félicitations précises et un tableau de réussites suffisent la plupart du temps. Les récompenses matérielles systématiques finissent souvent par remplacer l'envie d'apprendre. Une petite récompense ponctuelle pour un gros effort reste possible."),
        ("Mon ado ne veut plus que je l'aide, que faire ?", "C'est normal au collège. Restez disponible sans surveiller : demandez son planning de la semaine, proposez Devoirs faits au collège, et intéressez-vous à ce qu'il apprend plutôt qu'à ses notes."),
        ("Mon enfant fait ses devoirs en traînant pendant des heures, que faire ?", "Fixez une durée maximale (par exemple 20 minutes en primaire) avec un minuteur, découpez en missions, et commencez par une tâche facile. Si cela persiste, parlez-en à l'enseignant : la quantité ou la difficulté est peut-être inadaptée."),
    ],
    cta=[('ressources.html', 'Tableau de motivation', 'À imprimer gratuitement'),
         ('aider-son-enfant-a-faire-ses-devoirs.html', 'Le guide complet des devoirs', 'Rôle du parent, routine, méthode'),
         ('index.html', 'Exercices interactifs', 'Points, badges, correction immédiate')],
    sources=['dehaene', 'mallette'],
))

ARTICLES.append(dict(
    slug='combien-de-temps-de-devoirs-par-age', hub='parents', icon='⏱️',
    kicker='Guide parents · Organisation',
    title="Combien de temps de devoirs selon l'âge ? Repères du CP à la 3e",
    seo_title="Combien de temps de devoirs selon l'âge ?",
    description="Combien de temps doivent durer les devoirs en CP, CE1, CM2, 6e ou 3e ? Repères par classe, règles officielles, ce que dit la recherche et une routine du soir à imprimer.",
    intro="Il n'existe pas de durée officielle en France. Voici des repères raisonnables par classe, fondés sur les textes officiels et la recherche, pour un temps de devoirs efficace qui laisse aussi la place au jeu et au sommeil.",
    minutes=5,
    tldr=[
        "Primaire : <strong>pas de devoirs écrits</strong> officiellement ; lecture et leçons, environ <strong>10 à 30 minutes</strong> selon la classe.",
        "Collège : environ <strong>30 minutes à 1 h 30</strong> selon le niveau et les jours, avec l'aide gratuite de Devoirs faits.",
        "Plus long n'est pas mieux, surtout pour les plus jeunes : la régularité compte plus que la durée.",
        "Le sommeil passe avant : 9 à 11 heures par nuit entre 6 et 13 ans.",
    ],
    body=f"""
<h2>Les repères par classe</h2>
<p>Ces durées sont des <strong>repères indicatifs</strong> établis par École Facile à partir des textes officiels (pas de devoirs écrits en primaire) et des travaux de recherche cités plus bas. Ils concernent le travail quotidien, hors révisions d'un contrôle.</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Classe</th><th>Durée indicative par soir</th><th>Contenu typique</th></tr></thead>
<tbody>
<tr><td>CP</td><td>10 à 15 min</td><td>Lecture à voix haute, mots à apprendre</td></tr>
<tr><td>CE1-CE2</td><td>15 à 20 min</td><td>Lecture, leçons courtes, tables, mots</td></tr>
<tr><td>CM1-CM2</td><td>20 à 30 min</td><td>Leçons, conjugaison, tables, lecture</td></tr>
<tr><td>6e-5e</td><td>30 à 45 min</td><td>Exercices écrits, leçons, préparation des contrôles</td></tr>
<tr><td>4e-3e</td><td>45 min à 1 h 30</td><td>Exercices, révisions, préparation du brevet en 3e</td></tr>
</tbody></table></div>
<p>Si votre enfant dépasse régulièrement ces durées en travaillant sérieusement, ce n'est pas forcément un problème de volonté : la tâche est peut-être trop difficile ou mal comprise. Parlez-en à l'enseignant.</p>

<h2>Ce que disent les textes officiels</h2>
<p>À l'école élémentaire, la circulaire du 29 décembre 1956 interdit les devoirs écrits hors de la classe ; cette règle a été étendue au CP en 1964, puis reprise par la circulaire du 6 septembre 1994, qui limite le travail du soir à un travail oral ou à des leçons à apprendre. Au collège, aucun texte ne fixe de durée, mais le ministère a mis en place <strong>Devoirs faits</strong> (2017), obligatoire pour tous les élèves de 6e depuis la rentrée 2023.</p>

<h2>Ce que dit la recherche</h2>
<p>La synthèse de référence de Harris Cooper, Jorgianne Robinson et Erika Patall (université Duke, 2006) observe un lien positif entre devoirs et réussite, <strong>nettement plus fort au collège et au lycée qu'à l'école primaire</strong>. Harris Cooper cite aussi un repère répandu aux États-Unis, la « règle des 10 minutes » : environ 10 minutes de devoirs par année de scolarité. C'est une règle empirique, pas une norme ; nos repères sont plus prudents, surtout en primaire et au début du collège.</p>

<h2>Une routine du soir type</h2>
<ol class="g-steps">
<li><strong>De 16 h 30 à 17 h</strong> : goûter, jeu dehors, décompression.</li>
<li><strong>De 17 h à 17 h 20</strong> (primaire) ou <strong>de 17 h à 18 h</strong> (collège) : devoirs, le plus difficile en premier.</li>
<li><strong>5 minutes</strong> : on prépare le cartable du lendemain avec la <a href="ressources.html">checklist cartable</a>.</li>
<li><strong>Le soir</strong> : 5 minutes de relecture rapide avant de dormir (une leçon, quelques mots), puis coucher à heure fixe.</li>
</ol>
<div class="g-tip"><strong>Astuce :</strong> utilisez un minuteur visible. L'enfant sait quand cela s'arrête, ce qui réduit beaucoup les négociations.</div>

<h2>Et le week-end ?</h2>
<p>En primaire, une petite séance de lecture ou de jeu éducatif suffit. Au collège, planifiez le travail long (exposé, révisions) sur la semaine plutôt que tout le dimanche soir : notre <a href="ressources.html">planning de devoirs de la semaine</a> aide à répartir.</p>

{stat("9 à 11 h", "de sommeil par jour sont nécessaires entre 6 et 13 ans.", "Ministère de l'Éducation nationale, La Mallette des parents")}
""",
    faq=[
        ("Est-ce que les devoirs sont obligatoires en primaire ?", "Les devoirs écrits à la maison ne doivent pas être donnés à l'école élémentaire (circulaires de 1956, 1964 et 1994). Les leçons à apprendre et la lecture restent attendues."),
        ("Mon enfant de 6e travaille 2 heures par soir, est-ce trop ?", "C'est au-dessus des repères habituels. Vérifiez s'il travaille avec des distractions, s'il a compris les consignes, et parlez-en au professeur principal. Devoirs faits, obligatoire en 6e, permet aussi d'avancer au collège."),
        ("Faut-il faire des devoirs pendant les vacances ?", "Ce n'est pas obligatoire. Quelques minutes de lecture et des jeux de calcul gardent les acquis sans transformer les vacances en corvée. Nos exercices courts s'y prêtent bien."),
    ],
    cta=[('ressources.html', 'Planning de devoirs à imprimer', 'Semaine type, gratuit'),
         ('aider-son-enfant-a-faire-ses-devoirs.html', 'Aider son enfant à faire ses devoirs', 'Le guide complet'),
         ('entree-en-sixieme.html', "Réussir l'entrée en 6e", 'Organisation, Devoirs faits')],
    sources=['devoirs1956', 'devoirsfaits', 'bo2023', 'cooper', 'sommeil'],
))

ARTICLES.append(dict(
    slug='mon-enfant-n-y-arrive-pas', hub='parents', icon='🤝',
    kicker='Guide parents · Difficultés',
    title="Mon enfant dit « je n'y arrive pas » : que faire ?",
    seo_title="Enfant qui bloque : « je n'y arrive pas »",
    description="Pleurs, colère, « je suis nul » pendant les devoirs ? Les bons réflexes pour débloquer la situation, les phrases à dire et à éviter, et quand consulter.",
    intro="Un enfant qui bloque n'est ni paresseux ni « nul » : il est face à une tâche qui, à ce moment-là, lui paraît trop grande. Votre mission : la rendre plus petite.",
    minutes=6,
    tldr=[
        "D'abord <strong>calmer</strong> : pause de 5 minutes, verre d'eau, respiration.",
        "Ensuite <strong>découper</strong> : une seule petite étape réussissable.",
        "Revenir à un <strong>exemple</strong> de la leçon, puis faire un exercice presque identique.",
        "Remplacer « tu es nul » par « <strong>tu ne sais pas encore</strong> ».",
        "Si le blocage dure ou se répète, en parler à l'enseignant.",
    ],
    body=f"""
<h2>Pourquoi un enfant bloque-t-il ?</h2>
<p>Derrière « je n'y arrive pas », il y a souvent l'une de ces situations :</p>
<ul>
<li>il n'a <strong>pas compris la consigne</strong> (un mot inconnu suffit) ;</li>
<li>il lui <strong>manque une notion d'avant</strong> (par exemple les tables, pour la division) ;</li>
<li>il est <strong>fatigué</strong> ou <strong>stressé</strong>, et son attention s'effondre ;</li>
<li>il a peur de se tromper devant vous.</li>
</ul>

<h2>Les 5 réflexes qui débloquent</h2>
<ol class="g-steps">
<li><strong>Accueillir l'émotion</strong> : « Je vois que c'est difficile, on fait une pause et on reprend ensemble. » Un cerveau en colère ou en larmes n'apprend pas.</li>
<li><strong>Faire reformuler la consigne</strong> : « Explique-moi avec tes mots ce qu'on te demande. » Très souvent, le blocage est là.</li>
<li><strong>Revenir à la leçon</strong> : chercher ensemble un exemple résolu, le refaire en cachant la solution.</li>
<li><strong>Découper</strong> : « On fait seulement la première ligne. » Puis la suivante.</li>
<li><strong>Finir sur une réussite</strong>, même petite, et le dire : « Tu vois, tu as trouvé la méthode. »</li>
</ol>

<h2>Les phrases qui aident… et celles qui bloquent</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>À dire</th><th>À éviter</th></tr></thead>
<tbody>
<tr><td>« Tu ne sais pas <strong>encore</strong>. »</td><td>« C'est pourtant facile ! »</td></tr>
<tr><td>« Montre-moi où tu bloques. »</td><td>« Tu n'écoutes jamais en classe. »</td></tr>
<tr><td>« Qu'est-ce que tu as déjà essayé ? »</td><td>« Donne, je vais le faire. »</td></tr>
<tr><td>« L'erreur nous dit ce qu'il faut revoir. »</td><td>« Ta sœur, elle, y arrivait. »</td></tr>
</tbody></table></div>
<p>L'idée de « pas encore » est importante : elle montre que la compétence se construit. C'est aussi ce que décrit la recherche en sciences cognitives, pour laquelle le <strong>retour sur l'erreur</strong> est l'un des quatre piliers de l'apprentissage (Stanislas Dehaene).</p>

<h2>Et si je ne comprends pas moi-même l'exercice ?</h2>
<p>C'est fréquent au collège. Ce n'est pas grave, et c'est même une occasion : demandez à votre enfant de vous expliquer la leçon. Expliquer oblige à organiser ce qu'on sait. Vous pouvez aussi vous appuyer sur nos <a href="cours.html">leçons courtes</a> et nos pages d'aide pour les élèves, comme <a href="je-ne-comprends-pas-les-fractions.html">Je ne comprends pas les fractions</a> ou <a href="resoudre-un-probleme-de-maths.html">Je n'arrive pas à résoudre les problèmes</a>.</p>

<h2>Quand faut-il s'inquiéter ?</h2>
<p>Parlez-en à l'enseignant si :</p>
<ul>
<li>les blocages reviennent presque tous les soirs, sur des matières différentes ;</li>
<li>la lecture reste très lente ou très laborieuse au-delà du CE1 ;</li>
<li>votre enfant exprime une forte anxiété (maux de ventre avant l'école, refus d'y aller).</li>
</ul>
<p>L'enseignant pourra proposer une aide adaptée et, si besoin, orienter vers le médecin scolaire ou le médecin traitant. Le site officiel <a href="https://mallettedesparents.education.gouv.fr/" rel="noopener">La Mallette des parents</a> du ministère donne aussi des repères sur le dialogue avec l'école.</p>
""",
    faq=[
        ("Mon enfant pleure pendant les devoirs, est-ce que j'arrête ?", "Faites une vraie pause. Si les larmes reviennent, arrêtez pour ce soir et écrivez un mot à l'enseignant : « Il a essayé, il a bloqué à tel endroit. » C'est une information précieuse pour lui."),
        ("Faut-il faire les exercices à la place de l'enfant ?", "Non : l'enseignant ne verrait pas la difficulté. Mieux vaut un exercice inachevé mais honnête, accompagné d'un mot, qu'un exercice parfait fait par un adulte."),
        ("Les exercices en ligne peuvent-ils aider un enfant qui bloque ?", "Oui, s'ils sont courts et corrigés immédiatement : l'enfant voit tout de suite s'il a juste, sans attendre ni se sentir jugé. C'est le principe des exercices d'École Facile, du CP à la 3e."),
    ],
    cta=[('aide.html', "L'aide pour les élèves", 'Fractions, tables, problèmes…'),
         ('motiver-son-enfant-pour-les-devoirs.html', 'Motiver son enfant', '7 leviers concrets'),
         ('ressources.html', 'Fiches méthode à imprimer', 'Gratuites')],
    sources=['dehaene', 'mallette'],
))

ARTICLES.append(dict(
    slug='comment-apprendre-une-lecon', hub='parents', icon='🧠',
    kicker='Méthode · Apprendre',
    title="Comment apprendre une leçon efficacement : la méthode en 4 étapes",
    seo_title="Comment apprendre une leçon efficacement",
    description="Relire ne suffit pas. La méthode en 4 étapes pour retenir une leçon : comprendre, se tester, espacer, dormir. Fiche à imprimer.",
    intro="Relire sa leçon trois fois donne l'impression de la savoir. Mais une semaine plus tard, une grande partie s'est effacée. La recherche montre une méthode bien plus efficace, et elle tient en 4 étapes.",
    minutes=6,
    tldr=[
        "<strong>Comprendre</strong> d'abord : reformuler avec ses mots, trouver un exemple.",
        "<strong>Se tester</strong> : cacher la leçon et la redire, plutôt que la relire.",
        "<strong>Espacer</strong> : plusieurs petites séances (aujourd'hui, demain, puis 3 ou 4 jours plus tard).",
        "<strong>Dormir</strong> : le sommeil consolide ce qui a été appris.",
    ],
    body=f"""
<h2>Pourquoi relire ne suffit pas</h2>
<p>Quand on relit, tout paraît familier, et on croit savoir. C'est une illusion : reconnaître n'est pas se souvenir. Le jour du contrôle, il faut <strong>retrouver</strong> l'information seul, sans la leçon sous les yeux. C'est donc ce geste-là qu'il faut entraîner.</p>
{stat("61 % vs 40 %", "Une semaine après, des étudiants qui s'étaient entraînés à restituer un texte de mémoire en retenaient 61 %, contre 40 % pour ceux qui l'avaient relu.", "Roediger &amp; Karpicke, Psychological Science, 2006")}

<h2>La méthode en 4 étapes</h2>
<ol class="g-steps">
<li><strong>Comprendre.</strong> Lire la leçon une fois, lentement. Pour chaque paragraphe, se demander : « Qu'est-ce que ça veut dire ? Quel exemple je peux donner ? » Un mot inconnu ? On le cherche.</li>
<li><strong>Se tester.</strong> Cacher la leçon. Redire à voix haute, écrire les mots clés sur une feuille, refaire un exemple, ou répondre à des questions. Puis vérifier, et corriger ce qui manquait.</li>
<li><strong>Espacer.</strong> Recommencer le test le lendemain, puis quelques jours après. Trois séances de 10 minutes réparties valent mieux qu'une séance de 30 minutes la veille.</li>
<li><strong>Dormir.</strong> Une courte relecture-test avant le coucher, puis une vraie nuit : pendant le sommeil, le cerveau consolide ce qu'il a appris.</li>
</ol>
<p>Ces étapes correspondent aux quatre piliers de l'apprentissage décrits par Stanislas Dehaene : <strong>attention</strong> (étape 1), <strong>engagement actif</strong> et <strong>retour sur l'erreur</strong> (étape 2), <strong>consolidation</strong> (étapes 3 et 4).</p>

<h2>Adapter la méthode selon l'âge</h2>
<h3>En primaire (CP au CM2)</h3>
<ul>
<li>Le parent pose les questions : « Que veut dire… ? », « Donne-moi un exemple ».</li>
<li>Pour une poésie : un vers, puis deux, puis la strophe, en cachant à chaque fois.</li>
<li>Pour les mots ou les tables : petites cartes avec la question d'un côté et la réponse de l'autre.</li>
</ul>
<h3>Au collège (6e à 3e)</h3>
<ul>
<li>L'élève fabrique ses propres questions à partir de la leçon (5 questions par chapitre).</li>
<li>Il fait une carte mentale de mémoire, puis la compare avec le cours.</li>
<li>Il prévoit ses séances de révision dans un planning, plusieurs jours avant le contrôle.</li>
</ul>

<h2>Les exercices corrigés : la façon la plus simple de se tester</h2>
<p>Un exercice avec correction immédiate est un test : on cherche, on répond, on voit tout de suite si c'est juste. C'est l'idée des pages d'École Facile : <a href="cours.html">une leçon courte</a>, puis des <a href="index.html">exercices corrigés</a> sur le même thème, du CP à la 3e.</p>
<div class="g-tip"><strong>À imprimer :</strong> notre <a href="ressources.html">fiche méthode « Apprendre une leçon »</a> résume les 4 étapes pour l'avoir sous les yeux au bureau.</div>
""",
    faq=[
        ("Combien de fois faut-il réviser une leçon ?", "Au moins trois fois, de façon espacée : le jour même, le lendemain, et quelques jours plus tard. À chaque fois, en se testant plutôt qu'en relisant."),
        ("Les fiches de révision, ça marche ?", "Oui, si on s'en sert pour se tester (question d'un côté, réponse de l'autre). Recopier la leçon proprement prend du temps mais aide peu à retenir."),
        ("Mon enfant connaît sa leçon le soir et l'a oubliée le lendemain, pourquoi ?", "C'est l'oubli normal quand on apprend tout en une fois. Une séance courte de test le lendemain matin et quelques jours plus tard suffit à fixer la leçon."),
    ],
    cta=[('ressources.html', 'Fiche méthode à imprimer', 'Apprendre une leçon en 4 étapes'),
         ('cours.html', 'Toutes les leçons', 'Du CP à la 3e'),
         ('aider-son-enfant-a-faire-ses-devoirs.html', 'Le guide des devoirs', 'Pour les parents')],
    sources=['roediger', 'dunlosky', 'dehaene', 'sommeil'],
))

ARTICLES.append(dict(
    slug='soutien-scolaire-gratuit', hub='parents', icon='🤲',
    kicker='Guide parents · Aides de l\'école',
    title="Soutien scolaire gratuit : toutes les aides proposées par l'école, du CP à la 3e",
    seo_title="Soutien scolaire gratuit : les aides de l'école",
    description="Soutien scolaire gratuit : APC, stages de réussite, PPRE, Devoirs faits au collège, vacances apprenantes. Ce que l'école propose et comment le demander.",
    intro="Votre enfant a besoin d'un coup de pouce ? Avant de chercher des cours particuliers, sachez que l'école et le collège publics organisent eux-mêmes plusieurs aides, pendant l'année et pendant les vacances. Voici lesquelles, pour qui, et à qui les demander.",
    minutes=7,
    updated='2026-12-09', updated_fr='9 décembre 2026',
    tldr=[
        "À l'école (CP-CM2), l'enseignant peut proposer des <strong>activités pédagogiques complémentaires (APC)</strong> en petits groupes, en plus des 24 heures de classe.",
        "Pendant les vacances, des <strong>stages de réussite</strong> accueillent des élèves volontaires en difficulté en français ou en maths, par groupes de 5 ou 6 à l'école élémentaire.",
        "Au collège, <strong>Devoirs faits</strong> est gratuit : obligatoire en 6e, ouvert aux volontaires de la 5e à la 3e.",
        "Si les difficultés sont plus marquées, l'équipe peut mettre en place un <strong>PPRE</strong>, un plan d'aide personnalisé centré sur le français et les maths.",
        "La porte d'entrée est toujours la même : <strong>l'enseignant</strong> à l'école, le <strong>professeur principal</strong> au collège.",
    ],
    body=f"""
<h2>Quelles aides existent à l'école primaire ?</h2>
<h3>Les activités pédagogiques complémentaires (APC)</h3>
<p>Les APC ont lieu <strong>en plus des 24 heures d'enseignement hebdomadaires</strong>, en <strong>petits groupes</strong>, sous la conduite de l'enseignant. Elles servent à apporter des aides directes aux apprentissages, des aides méthodologiques ou à participer à des activités inscrites au projet d'école. Demandez à l'enseignant si votre enfant peut en bénéficier et à quel moment elles ont lieu.</p>

<h3>Les stages de réussite pendant les vacances</h3>
<p>Les stages de réussite s'adressent aux <strong>élèves volontaires</strong> qui éprouvent des difficultés en français et/ou en mathématiques. Ils sont animés par des enseignants volontaires, qui adaptent le contenu aux besoins de chaque élève.</p>
{stat("5 jours × 3 h", "À l'école élémentaire, un stage de réussite dure cinq jours, à raison de trois heures par jour, avec des groupes de cinq ou six élèves. Ils sont organisés à l'automne, au printemps, au début et à la fin des vacances d'été.", "Projet annuel de performances « Enseignement scolaire », PLF 2027")}
<p>Ces stages, d'abord pensés pour les CM1 et CM2, ont été élargis à tous les niveaux en 2020 ; depuis le printemps 2023, ils sont aussi proposés aux élèves de CP. Lorsqu'ils font partie d'un plan d'aide personnalisé (PPRE), il faut l'<strong>accord des parents</strong>, et ils sont limités à trois semaines par an. Si vous pensez que votre enfant en aurait besoin, parlez-en à l'enseignant bien avant les vacances.</p>

<h3>Et les devoirs du soir ?</h3>
<p>À l'école élémentaire, l'enseignant ne peut pas donner de travail <strong>écrit</strong> à faire en dehors de la classe : le soir, c'est de la lecture, une petite recherche ou des leçons à apprendre. Pour organiser ce moment sans conflit, lisez notre guide <a href="aider-son-enfant-a-faire-ses-devoirs.html">Aider son enfant à faire ses devoirs</a>.</p>

<h2>Quelles aides au collège ?</h2>
<h3>Devoirs faits : l'aide aux devoirs au collège</h3>
<p><strong>Devoirs faits</strong> permet de faire ses devoirs au collège, avant de rentrer chez soi, sur un temps d'étude accompagnée. Il est <strong>gratuit</strong>, <strong>obligatoire pour tous les élèves de 6e</strong> et ouvert aux élèves <strong>volontaires de la 5e à la 3e</strong>. Il vise en priorité les élèves qui n'ont pas à la maison les meilleures conditions pour travailler.</p>
{stat("≈ 3 h", "par semaine et par élève : c'est le volume horaire indiqué par le ministère pour Devoirs faits. Chaque collège fixe ensuite sa propre organisation.", "Projet annuel de performances « Enseignement scolaire », PLF 2027")}
<p>Les élèves sont encadrés par des enseignants volontaires, des assistants d'éducation, des volontaires du service civique, des associations ou des étudiants. Vous êtes informé du travail effectué par votre enfant, et certains collèges proposent aussi une version <strong>à distance</strong>. Pour l'inscrire, adressez-vous au professeur principal ou à la vie scolaire.</p>

<h3>Les autres accompagnements au collège</h3>
<ul>
<li><strong>L'accompagnement personnalisé</strong> concerne tous les collégiens : il s'appuie sur la différenciation selon les besoins et vise une autonomie progressive dans le travail personnel.</li>
<li><strong>En 6e et en 5e</strong>, depuis la rentrée 2026, un accompagnement renforcé peut être mis en place en français et en mathématiques, par exemple avec des groupes à effectifs réduits ou constitués selon les besoins repérés par les professeurs.</li>
<li><strong>En 4e et en 3e</strong>, un soutien renforcé peut être proposé aux élèves pour préparer le diplôme national du brevet.</li>
<li><strong>L'accompagnement éducatif</strong> (aide au travail personnel, sport, culture, langues) concerne principalement les collèges de l'éducation prioritaire (REP et REP+).</li>
</ul>
<p>Pour bien démarrer le collège, lisez aussi <a href="entree-en-sixieme.html">Réussir l'entrée en 6e</a>.</p>

<h2>Qu'est-ce qu'un PPRE ?</h2>
<p>Le <strong>programme personnalisé de réussite éducative</strong> (PPRE) est un plan d'actions individualisé, mis en place quand l'équipe éducative repère chez un élève des difficultés qui risquent de gêner sa scolarité. Il existe à l'école comme au collège. Il se concentre essentiellement sur le <strong>français</strong> et les <strong>mathématiques</strong> (parfois aussi la première langue vivante) et prévoit un moyen de mesurer les progrès.</p>
<p>Bon à savoir : à l'école primaire, depuis le décret du 16 mars 2024, la participation de l'élève au dispositif d'aide mis en place par l'équipe pédagogique est <strong>obligatoire</strong>.</p>
<p>Votre accord n'est pas nécessaire pour mettre en place un PPRE, mais votre adhésion aide beaucoup à sa réussite. N'hésitez pas à demander à l'enseignant quels sont les objectifs du PPRE et comment vous pouvez y contribuer à la maison.</p>

<h2>Et pendant les vacances d'été ?</h2>
<p>L'opération <strong>Vacances apprenantes</strong>, reconduite pour l'été 2026, regroupe plusieurs dispositifs qui mêlent renforcement scolaire et activités culturelles ou sportives, pour les élèves du CP à la terminale. Par exemple, l'<strong>École ouverte</strong> propose, pendant les vacances, un programme associant renforcement scolaire et activités sportives et culturelles, dans l'école ou le collège de l'élève ou dans un établissement proche. Les stages de réussite en font aussi partie. Pour savoir ce qui est proposé près de chez vous, renseignez-vous auprès de l'école ou du collège. Pour garder les acquis à la maison, voyez aussi <a href="reviser-pendant-les-vacances.html">Réviser pendant les vacances</a>.</p>

<h2>Comment demander de l'aide pour votre enfant ?</h2>
<ol class="g-steps">
<li><strong>Notez ce que vous observez</strong> : quelle matière, quel type d'exercice, depuis quand, combien de temps prennent les devoirs.</li>
<li><strong>Demandez un rendez-vous</strong> à l'enseignant (école) ou au professeur principal (collège), par le cahier de liaison ou l'ENT.</li>
<li><strong>Posez des questions précises</strong> : « Mon enfant peut-il participer aux APC ? », « Y a-t-il un stage de réussite aux prochaines vacances ? », « Comment l'inscrire à Devoirs faits ? »</li>
<li><strong>Faites le point</strong> quelques semaines plus tard sur ce qui a changé.</li>
</ol>
<div class="g-tip"><strong>À la maison, en complément :</strong> des séances courtes et régulières suffisent. Nos <a href="exercices-gratuits.html">exercices gratuits et corrigés</a>, nos leçons courtes et nos <a href="ressources.html">fiches à imprimer</a> suivent le programme du CP à la 3e, sans inscription ni publicité. Si votre enfant bloque, lisez <a href="mon-enfant-n-y-arrive-pas.html">Mon enfant dit « je n'y arrive pas »</a>.</div>
""",
    faq=[
        ("Devoirs faits est-il payant ?", "Non. Devoirs faits est gratuit. Il est obligatoire pour tous les élèves de 6e et ouvert aux élèves volontaires de la 5e à la 3e. Renseignez-vous auprès du professeur principal ou de la vie scolaire pour l'organisation dans le collège de votre enfant."),
        ("Mon enfant peut-il refuser l'aide proposée par l'école ?", "À l'école primaire, la participation de l'élève au dispositif d'aide mis en place par l'équipe pédagogique est obligatoire depuis le décret du 16 mars 2024. Les stages de réussite, eux, reposent sur le volontariat de l'élève et, dans le cadre d'un PPRE, sur l'accord des parents. En cas de question, parlez-en directement avec l'enseignant."),
        ("Qu'est-ce que les APC ?", "Les activités pédagogiques complémentaires ont lieu en plus des 24 heures de classe hebdomadaires, en petits groupes, avec l'enseignant. Elles servent à aider directement les élèves dans leurs apprentissages, à leur donner des méthodes ou à mener des activités du projet d'école."),
        ("Mon enfant est en CP, peut-il suivre un stage de réussite ?", "Oui, c'est possible : depuis le printemps 2023, les stages de réussite sont aussi proposés aux élèves de CP. Parlez-en à l'enseignant bien avant les vacances."),
        ("Faut-il donner son accord pour un PPRE ?", "Non, votre accord n'est pas nécessaire pour mettre en place un PPRE. Mais votre adhésion facilite sa réussite : demandez à l'enseignant les objectifs du plan et comment le soutenir à la maison."),
    ],
    cta=[('exercices-gratuits.html', 'Exercices gratuits du CP à la 3e', 'Corrigés, sans inscription'),
         ('aider-son-enfant-a-faire-ses-devoirs.html', 'Aider son enfant à faire ses devoirs', 'Le guide complet'),
         ('ressources.html', 'Fiches à imprimer', 'Plannings, méthodes, exercices avec corrigé')],
    sources=['pap2027', 'ih2ef_accomp', 'ih2ef_college', 'sp_decrochage', 'sp_devoirs_prim', 'sp_vacances'],
))

# ════════════════════════════════════════════════════════════════════
# CLUSTER PARENTS — PROGRAMME ET RESSOURCES
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='exercices-gratuits', hub='parents', pillar=True, icon='🎁',
    kicker='Guide parents · Ressources gratuites',
    title="Exercices gratuits du CP à la 3e : alignés sur le programme et corrigés",
    seo_title="Exercices gratuits du CP à la 3e, corrigés",
    description="Exercices gratuits et corrigés du CP à la 3e, alignés sur le programme : maths, français, histoire-géo, anglais. Sans pub, sans inscription.",
    intro="École Facile propose gratuitement, sans publicité et sans inscription obligatoire, des exercices interactifs corrigés pour chaque classe du CP à la 3e, des leçons courtes et des fiches à imprimer.",
    minutes=4,
    tldr=[
        "Des exercices <strong>interactifs et corrigés immédiatement</strong> pour les 9 niveaux, du CP à la 3e.",
        "Maths, français, histoire-géographie, anglais (collège) et EPS, organisés selon le <strong>programme officiel</strong>.",
        "<strong>Gratuit, sans publicité</strong>, utilisable sans compte ; de nouveaux exercices sont ajoutés régulièrement.",
        "Des <strong>fiches à imprimer</strong> avec corrigé, des plannings et des checklists dans les ressources.",
    ],
    body="""
<h2>Choisir la classe de votre enfant</h2>
<p>Chaque page « programme » résume ce qu'il faut savoir en fin d'année et renvoie vers les leçons et les exercices correspondants.</p>
<div class="g-cta">
<a href="programme-cp.html">CP<small>Lire, compter jusqu'à 100</small></a>
<a href="programme-ce1.html">CE1<small>Nombres jusqu'à 1 000, premières tables</small></a>
<a href="programme-ce2.html">CE2<small>Tables, division, imparfait</small></a>
<a href="programme-cm1.html">CM1<small>Fractions, décimaux, impératif</small></a>
<a href="programme-cm2.html">CM2<small>Proportionnalité, phrase complexe</small></a>
<a href="programme-6e.html">6e<small>Fractions, nombres décimaux</small></a>
<a href="programme-5e.html">5e<small>Calcul littéral, puissances</small></a>
<a href="programme-4e.html">4e<small>Équations, Pythagore</small></a>
<a href="programme-3e.html">3e<small>Fonctions, préparation du brevet</small></a>
</div>

<h2>Comment sont conçus nos exercices</h2>
<ul>
<li><strong>Alignés sur le programme</strong> de l'Éducation nationale pour chaque classe et chaque thème.</li>
<li><strong>Correction immédiate</strong> : l'enfant voit tout de suite s'il a juste, ce qui en fait de véritables petits tests de mémoire, l'une des techniques les plus efficaces pour retenir (Dunlosky et al., 2013).</li>
<li><strong>Courts</strong> : 4 à 5 questions par exercice, pour travailler 10 minutes sans se lasser.</li>
<li><strong>Vérifiés</strong> : une seule réponse juste par question ; pour les nouveaux exercices, chaque réponse calculable est recalculée par programme avant publication.</li>
<li><strong>Motivants</strong> : points d'expérience et badges pour rendre les progrès visibles.</li>
</ul>

<h2>Comment les utiliser à la maison</h2>
<ol class="g-steps">
<li>Lisez la <a href="cours.html">leçon courte</a> du thème avec votre enfant (2 à 3 minutes).</li>
<li>Laissez-le faire un exercice seul, puis regardez ensemble les erreurs.</li>
<li>Refaites le même thème quelques jours plus tard : c'est la répétition espacée qui fixe les connaissances.</li>
</ol>
<p>Pour la méthode complète, lisez <a href="aider-son-enfant-a-faire-ses-devoirs.html">Aider son enfant à faire ses devoirs</a> et <a href="comment-apprendre-une-lecon.html">Comment apprendre une leçon efficacement</a>.</p>

<h2>Des fiches gratuites à imprimer</h2>
<p>Pour travailler sans écran : tables de multiplication, calcul mental, fractions et conjugaison, chaque fois <strong>avec le corrigé</strong>, ainsi que des plannings et des checklists pour organiser la semaine. Tout est dans les <a href="ressources.html">ressources gratuites</a>.</p>

<h2>Votre enfant bloque sur une notion ?</h2>
<p>Nos pages d'aide expliquent simplement les notions qui posent le plus souvent problème : <a href="je-ne-comprends-pas-les-fractions.html">les fractions</a>, <a href="apprendre-les-tables-de-multiplication.html">les tables de multiplication</a>, <a href="resoudre-un-probleme-de-maths.html">les problèmes de maths</a>.</p>
""",
    faq=[
        ("Les exercices d'École Facile sont-ils vraiment gratuits ?", "Oui. Le site est gratuit et sans publicité. Créer un compte est facultatif : il sert seulement à garder ses points et sa progression."),
        ("Les exercices suivent-ils le programme officiel ?", "Oui, ils sont organisés par classe et par thème selon les programmes de l'Éducation nationale du cycle 2 (CP-CE2), du cycle 3 (CM1-6e) et du cycle 4 (5e-3e)."),
        ("Peut-on imprimer les exercices ?", "Les exercices interactifs se font à l'écran, mais des fiches PDF à imprimer, avec corrigé, sont disponibles dans la page Ressources."),
    ],
    cta=[('ressources.html', 'Fiches à imprimer', 'PDF gratuits avec corrigé'),
         ('cours.html', 'Toutes les leçons', 'Courtes et illustrées'),
         ('index.html', 'Commencer les exercices', 'Choisir sa classe')],
    sources=['programmes', 'roediger', 'dunlosky'],
))

ARTICLES.append(dict(
    slug='entree-en-sixieme', hub='parents', icon='🎒',
    kicker='Guide parents · Collège',
    title="Réussir l'entrée en 6e : organisation, devoirs et conseils pour les parents",
    seo_title="Entrée en 6e : aider son enfant à réussir",
    description="Plusieurs professeurs, agenda, Devoirs faits obligatoire : comment accompagner votre enfant à l'entrée en 6e. Conseils et checklist.",
    intro="L'entrée en 6e change beaucoup de choses : plusieurs professeurs, un emploi du temps qui varie, plus d'autonomie. Les élèves qui s'en sortent le mieux sont souvent ceux qui sont les mieux organisés.",
    minutes=6,
    tldr=[
        "Le défi principal de la 6e est l'<strong>organisation</strong> : agenda, cartable, emploi du temps.",
        "Depuis 2023, <strong>Devoirs faits</strong> est obligatoire et gratuit pour tous les élèves de 6e.",
        "Vérifiez l'agenda (ou l'ENT) <strong>avec</strong> votre enfant les premières semaines, puis laissez-le faire seul.",
        "Revoir les bases du CM2 (fractions, décimaux, conjugaison) sécurise le début d'année.",
    ],
    body=f"""
<h2>Ce qui change vraiment en 6e</h2>
<ul>
<li><strong>Un professeur par matière</strong>, avec ses propres habitudes et exigences.</li>
<li><strong>Un emploi du temps</strong> différent chaque jour, parfois avec des semaines A et B.</li>
<li><strong>Un agenda ou un cahier de textes en ligne</strong> (l'ENT) à consulter soi-même.</li>
<li><strong>Des devoirs écrits</strong>, et des contrôles annoncés à l'avance qu'il faut préparer sur plusieurs jours.</li>
</ul>

<h2>Devoirs faits : une aide gratuite à utiliser</h2>
{stat("Obligatoire", "Depuis la rentrée 2023, l'accompagnement aux devoirs Devoirs faits est rendu obligatoire pour tous les élèves de 6e.", "Bulletin officiel n° 16 du 20 avril 2023")}
<p>Ce temps d'étude, encadré au collège, permet à votre enfant de faire une partie de ses devoirs avec un adulte disponible pour l'aider. Demandez-lui ce qu'il y fait, et encouragez-le à y poser ses questions.</p>

<h2>L'organisation en 5 habitudes</h2>
<ol class="g-steps">
<li><strong>Chaque soir</strong> : on regarde l'agenda pour le lendemain <em>et</em> pour la semaine.</li>
<li><strong>Le cartable se fait la veille</strong>, avec l'emploi du temps sous les yeux (notre <a href="ressources.html">checklist cartable</a> aide beaucoup).</li>
<li><strong>Un contrôle annoncé</strong> = trois petites séances de révision réparties, pas une seule la veille.</li>
<li><strong>Un endroit fixe</strong> pour les affaires de classe et un pour les devoirs.</li>
<li><strong>Le week-end</strong> : 10 minutes pour faire le point sur la semaine suivante.</li>
</ol>

<h2>Revoir les bases du CM2 avant et pendant la 6e</h2>
<p>La 6e appartient au même cycle que le CM1 et le CM2 (le cycle 3) : elle consolide ce qui a été vu à l'école. Revoir quelques notions clés rassure et fait gagner du temps :</p>
<div class="g-cta">
<a href="fractions-cm2.html">Fractions CM2<small>Exercices corrigés</small></a>
<a href="decimaux-cm2.html">Nombres décimaux CM2<small>Exercices corrigés</small></a>
<a href="conjugaison-cm2.html">Conjugaison CM2<small>Exercices corrigés</small></a>
<a href="programme-6e.html">Programme de 6e<small>Ce qu'il faut savoir</small></a>
</div>

<h2>Le rôle des parents en 6e</h2>
<p>Les premières semaines, faites <strong>avec</strong> votre enfant : regarder l'agenda, préparer le cartable, planifier les révisions. Puis, petit à petit, laissez-le faire seul et vérifiez seulement. L'objectif de l'année est qu'il devienne autonome.</p>
<p>Restez aussi en lien avec le collège : réunion de rentrée, professeur principal, carnet de liaison. Le site officiel <a href="https://mallettedesparents.education.gouv.fr/" rel="noopener">La Mallette des parents</a> explique le fonctionnement du collège.</p>
""",
    faq=[
        ("Devoirs faits est-il payant ?", "Non, Devoirs faits est gratuit. Il est obligatoire en 6e depuis la rentrée 2023 et proposé aux autres niveaux du collège selon l'organisation de chaque établissement."),
        ("Mon enfant oublie toujours ses affaires, que faire ?", "Préparez le cartable la veille avec l'emploi du temps et une checklist affichée près du bureau. Après quelques semaines, l'habitude s'installe."),
        ("Combien de temps de devoirs en 6e ?", "Comptez en moyenne 30 à 45 minutes par soir, plus les révisions avant un contrôle. Si c'est beaucoup plus, parlez-en au professeur principal."),
    ],
    cta=[('ressources.html', 'Checklist cartable et planning', 'À imprimer'),
         ('programme-6e.html', 'Le programme de 6e', 'Leçons et exercices'),
         ('combien-de-temps-de-devoirs-par-age.html', 'Temps de devoirs par âge', 'Repères CP-3e')],
    sources=['bo2023', 'devoirsfaits', 'eduscoldf', 'mallette'],
))

# ════════════════════════════════════════════════════════════════════
# CLUSTER ÉLÈVES — « JE NE COMPRENDS PAS… »
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='je-ne-comprends-pas-les-fractions', hub='aide', icon='🍕',
    kicker='Aide élèves · Maths',
    title="Je ne comprends pas les fractions : l'explication simple",
    seo_title="Je ne comprends pas les fractions : explication",
    description="Les fractions expliquées simplement avec des pizzas : numérateur, dénominateur, comparer, additionner. Erreurs à éviter et exercices corrigés.",
    intro="Pas de panique : une fraction, c'est juste une façon de dire « combien de parts on prend » quand on a coupé quelque chose en parts égales. On reprend tout depuis le début.",
    minutes=5,
    tldr=[
        "Dans <strong>3/4</strong>, le 4 (en bas) dit en combien de parts égales on coupe, le 3 (en haut) combien de parts on prend.",
        "Même nombre en bas : la plus grande fraction est celle qui a <strong>le plus grand nombre en haut</strong>.",
        "Même nombre en haut : la plus grande est celle qui a <strong>le plus petit nombre en bas</strong> (les parts sont plus grosses).",
        "Pour additionner 2/5 + 1/5, on ajoute les nombres du haut : <strong>3/5</strong>. Le bas ne change pas.",
    ],
    body="""
<h2>C'est quoi, une fraction ?</h2>
<p>Imagine une pizza coupée en <strong>4 parts égales</strong>. Tu en manges <strong>3</strong>. Tu as mangé <strong>3/4</strong> de la pizza (on dit « trois quarts »).</p>
<ul>
<li>Le nombre <strong>du bas</strong> s'appelle le <strong>dénominateur</strong> : en combien de parts égales on a coupé (ici 4).</li>
<li>Le nombre <strong>du haut</strong> s'appelle le <strong>numérateur</strong> : combien de parts on prend (ici 3).</li>
</ul>
<div class="g-tip"><strong>Pour t'en souvenir :</strong> le <strong>D</strong>énominateur est en <strong>D</strong>essous.</div>
<p>Attention, les parts doivent être <strong>égales</strong>. Une pizza coupée en 4 morceaux de tailles différentes, ce ne sont pas des quarts.</p>

<h2>Comment lire une fraction ?</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Fraction</th><th>On lit</th></tr></thead>
<tbody>
<tr><td>1/2</td><td>un demi</td></tr>
<tr><td>1/3</td><td>un tiers</td></tr>
<tr><td>3/4</td><td>trois quarts</td></tr>
<tr><td>2/5</td><td>deux cinquièmes</td></tr>
<tr><td>7/10</td><td>sept dixièmes</td></tr>
</tbody></table></div>

<h2>Comparer deux fractions</h2>
<h3>Cas 1 : le même nombre en bas</h3>
<p>Les parts ont la même taille. Celui qui en prend le plus a la plus grande fraction : <strong>3/8 &lt; 5/8</strong>.</p>
<h3>Cas 2 : le même nombre en haut</h3>
<p>C'est là que beaucoup d'élèves se trompent ! Compare <strong>1/3</strong> et <strong>1/4</strong>. Une pizza coupée en 3 donne des parts <strong>plus grosses</strong> qu'une pizza coupée en 4. Donc <strong>1/3 &gt; 1/4</strong>.</p>
<div class="g-warn"><strong>Erreur fréquente :</strong> penser que 1/4 est plus grand que 1/3 « parce que 4 est plus grand que 3 ». Plus on coupe en parts nombreuses, plus chaque part est petite.</div>
<h3>Cas 3 : comparer à 1</h3>
<p>Si le haut est plus petit que le bas, la fraction est plus petite que 1 (3/4 &lt; 1). Si le haut et le bas sont égaux, elle vaut 1 (4/4 = 1). Si le haut est plus grand, elle est plus grande que 1 (5/4 &gt; 1 : c'est une pizza entière et encore un quart).</p>

<h2>Des fractions égales</h2>
<p>La moitié d'une pizza, c'est 1/2. C'est aussi 2/4, ou 4/8 : la même quantité, coupée en plus de parts. Pour trouver une fraction égale, on <strong>multiplie (ou divise) le haut et le bas par le même nombre</strong> : 1/3 = 2/6 (on a fait × 2 en haut et en bas).</p>

<h2>Additionner des fractions (même dénominateur)</h2>
<p>On additionne les nombres du haut, et le nombre du bas <strong>ne change pas</strong> : 2/5 + 1/5 = 3/5.</p>
<div class="g-warn"><strong>Erreur fréquente :</strong> écrire 1/5 + 1/5 = 2/10. Non ! Deux parts de cinquième, ce sont 2 cinquièmes : <strong>2/5</strong>.</div>

<h2>Je m'entraîne</h2>
<p>Choisis ta classe. Commence par la leçon si tu as un doute, puis fais les exercices : la correction est immédiate.</p>
<div class="g-cta">
<a href="fractions-ce1.html">Fractions CE1<small>Partager en parts égales</small></a>
<a href="fiche1.html">Fractions CE2<small>Je découpe, je compare, je calcule</small></a>
<a href="fractions-cm1.html">Fractions CM1<small>Lire, comparer, additionner</small></a>
<a href="fractions-cm2.html">Fractions CM2<small>Fractions décimales</small></a>
<a href="fractions-6e.html">Fractions 6e<small>Quotients, fraction d'une quantité</small></a>
<a href="fractions-5e.html">Fractions 5e<small>Additionner, comparer</small></a>
</div>
<p>Leçons : <a href="cours-fractions-ce2.html">cours CE2</a> · <a href="cours-fractions-cm1.html">cours CM1</a> · <a href="cours-fractions-cm2.html">cours CM2</a> · <a href="cours-fractions-6e.html">cours 6e</a>. Et pour t'entraîner sur papier : la <a href="ressources.html">fiche d'exercices de fractions CM1 avec corrigé</a>.</p>
""",
    faq=[
        ("Quelle est la différence entre numérateur et dénominateur ?", "Le dénominateur (en bas) indique en combien de parts égales on partage. Le numérateur (en haut) indique combien de parts on prend."),
        ("Pourquoi 1/3 est-il plus grand que 1/4 ?", "Parce qu'en coupant une pizza en 3, chaque part est plus grosse qu'en la coupant en 4. Avec le même numérateur, plus le dénominateur est petit, plus la fraction est grande."),
        ("Comment savoir si une fraction est plus grande que 1 ?", "Si le numérateur (en haut) est plus grand que le dénominateur (en bas), la fraction est plus grande que 1. Par exemple, 7/4 > 1."),
    ],
    cta=[('fractions-cm1.html', 'Exercices fractions CM1', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche fractions à imprimer', 'Avec corrigé'),
         ('aide.html', "Toute l'aide aux élèves", 'Tables, problèmes…')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='apprendre-les-tables-de-multiplication', hub='aide', icon='✖️',
    kicker='Aide élèves · Maths',
    title="Je n'arrive pas à apprendre mes tables de multiplication : 6 astuces",
    seo_title="Apprendre les tables de multiplication : 6 astuces",
    description="Tu n'arrives pas à retenir tes tables ? Il n'y a que 36 résultats à apprendre. 6 astuces, 5 minutes par jour et des fiches gratuites.",
    intro="Bonne nouvelle : les tables, ce n'est pas 100 résultats à apprendre par cœur. Avec quelques astuces, il n'en reste que 36. Et 5 minutes par jour suffisent.",
    minutes=5,
    tldr=[
        "3 × 7 = 7 × 3 : grâce à cela, il ne reste que <strong>36 résultats</strong> à apprendre (tables de 2 à 9).",
        "Astuces : × 2 = double, × 4 = double du double, × 5 = moitié de × 10, × 9 = × 10 moins une fois.",
        "<strong>5 minutes par jour</strong> à se tester valent mieux qu'une heure le dimanche.",
        "On commence par les tables faciles (2, 5, 10), puis 3, 4, et on finit par 6, 7, 8, 9.",
    ],
    body="""
<h2>Il n'y a que 36 résultats à apprendre</h2>
<p>La table de 1 est facile (1 × 6 = 6) et celle de 10 aussi (10 × 6 = 60). Ensuite, <strong>l'ordre ne compte pas</strong> : 3 × 7 = 7 × 3 = 21. Si tu sais l'un, tu sais l'autre !</p>
<p>Pour les tables de 2 à 9, il ne reste donc que <strong>36 multiplications différentes</strong>. Et beaucoup se trouvent avec des astuces.</p>

<h2>6 astuces pour trouver le résultat</h2>
<h3>1. Table de 2 : le double</h3>
<p>2 × 8, c'est le double de 8 : 8 + 8 = <strong>16</strong>.</p>
<h3>2. Table de 4 : le double du double</h3>
<p>4 × 7 : le double de 7, c'est 14, et le double de 14, c'est <strong>28</strong>.</p>
<h3>3. Table de 5 : la moitié de la table de 10</h3>
<p>5 × 8 : 10 × 8 = 80, et la moitié de 80, c'est <strong>40</strong>. Les résultats finissent toujours par 0 ou 5.</p>
<h3>4. Table de 8 : le double de la table de 4</h3>
<p>8 × 6 : 4 × 6 = 24, et le double de 24, c'est <strong>48</strong>.</p>
<h3>5. Table de 9 : dix fois moins une fois</h3>
<p>9 × 7 : 10 × 7 = 70, puis 70 − 7 = <strong>63</strong>. Autre astuce : dans la table de 9 (de 9 × 2 à 9 × 10), les deux chiffres du résultat font toujours 9 quand on les additionne (6 + 3 = 9, 7 + 2 = 9).</p>
<h3>6. Table de 6 : cinq fois plus une fois</h3>
<p>6 × 7 : 5 × 7 = 35, puis 35 + 7 = <strong>42</strong>.</p>

<h2>La méthode des 5 minutes par jour</h2>
<ol class="g-steps">
<li><strong>Choisis une seule table</strong> (ou une moitié de table) pour la semaine.</li>
<li><strong>Récite-la</strong> une fois dans l'ordre, puis <strong>dans le désordre</strong> : c'est le désordre qui compte au contrôle.</li>
<li><strong>Teste-toi</strong> : cartes avec la multiplication d'un côté et le résultat de l'autre, ou exercices corrigés.</li>
<li><strong>Mets de côté</strong> les résultats que tu rates et revois-les le lendemain.</li>
<li><strong>Chaque jour</strong>, refais aussi deux minutes sur les tables des semaines d'avant.</li>
</ol>
<div class="g-tip"><strong>Pourquoi ça marche :</strong> se tester (plutôt que relire) et revoir un peu chaque jour font partie des techniques les plus efficaces pour retenir, selon une grande synthèse de recherches (Dunlosky et al., 2013).</div>

<h2>Dans quel ordre apprendre les tables ?</h2>
<p>D'abord les plus faciles : <strong>2, 5 et 10</strong>. Puis <strong>3 et 4</strong>. Enfin <strong>6, 7, 8 et 9</strong>, avec les astuces ci-dessus. Les plus difficiles sont souvent celles de 7 et de 8 : les autres tables t'en donnent déjà une bonne partie (7 × 2, 7 × 3, 8 × 5…) !</p>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="tables-ce2.html">Tables de multiplication CE2<small>Exercices corrigés</small></a>
<a href="multiplication-ce1.html">Multiplication CE1<small>Comprendre la multiplication</small></a>
<a href="multiplication-division-ce2.html">Multiplication et division CE2<small>Exercices corrigés</small></a>
<a href="calcul-mental-cm1.html">Calcul mental CM1<small>Pour aller plus vite</small></a>
</div>
<p>Sur papier : imprime l'<a href="ressources.html">affiche des tables de multiplication</a> et la <a href="ressources.html">fiche de 40 multiplications avec corrigé</a>.</p>
""",
    faq=[
        ("Combien de temps faut-il pour apprendre les tables de multiplication ?", "Avec 5 minutes par jour et une table par semaine environ, la plupart des enfants les connaissent en quelques semaines. Ensuite, quelques minutes de révision régulières les gardent en mémoire."),
        ("En quelle classe apprend-on les tables ?", "On les commence en CE1 et on doit toutes les connaître à la fin du CE2, qui termine le cycle 2. Elles servent ensuite pour la division, les fractions et le calcul mental."),
        ("Quelle est la table la plus difficile ?", "Souvent celles de 7 et de 8. Mais grâce à l'ordre qui ne compte pas (7 × 3 = 3 × 7), presque tous leurs résultats se trouvent déjà dans les autres tables."),
    ],
    cta=[('tables-ce2.html', 'Exercices tables CE2', 'Corrigés tout de suite'),
         ('ressources.html', 'Affiche et fiche à imprimer', 'Gratuites'),
         ('aide.html', "Toute l'aide aux élèves", 'Fractions, problèmes…')],
    sources=['roediger', 'dunlosky', 'programmes'],
))

ARTICLES.append(dict(
    slug='resoudre-un-probleme-de-maths', hub='aide', icon='🔎',
    kicker='Aide élèves · Maths',
    title="Je n'arrive pas à résoudre les problèmes de maths : la méthode en 5 étapes",
    seo_title="Résoudre un problème de maths en 5 étapes",
    description="Quelle opération choisir ? La méthode en 5 étapes pour résoudre un problème de maths, avec exemples corrigés, pièges et exercices.",
    intro="Le plus difficile dans un problème, ce n'est pas le calcul : c'est de comprendre l'histoire. Avec ces 5 étapes, tu sauras toujours par où commencer.",
    minutes=6,
    tldr=[
        "<strong>1. Lire</strong> l'histoire et la redire avec tes mots.",
        "<strong>2. Trouver la question</strong> : que cherche-t-on ?",
        "<strong>3. Faire un schéma</strong> pour voir les nombres, puis choisir l'opération.",
        "<strong>4. Calculer</strong>, puis <strong>5. vérifier</strong> et écrire une phrase réponse.",
        "Attention : « de plus » ne veut pas toujours dire « addition » !",
    ],
    body="""
<h2>Les 5 étapes</h2>
<ol class="g-steps">
<li><strong>Je lis et je raconte.</strong> Lis le problème deux fois. Puis raconte l'histoire sans les nombres : « Quelqu'un achète des choses et on veut savoir combien il paie. »</li>
<li><strong>Je trouve la question.</strong> Souligne-la. Que cherche-t-on : un total ? une différence ? un partage ?</li>
<li><strong>Je fais un schéma.</strong> Dessine des barres, des paquets ou un tableau avec les nombres. Le schéma montre quelle opération faire.</li>
<li><strong>Je calcule.</strong> Pose l'opération si besoin.</li>
<li><strong>Je vérifie et je réponds.</strong> Est-ce que le résultat est logique ? Écris une phrase réponse avec l'unité (€, cm, minutes…).</li>
</ol>

<h2>Un exemple corrigé</h2>
<p><strong>Problème :</strong> Inès achète 3 cahiers à 2 € chacun et un stylo à 4 €. Combien paie-t-elle en tout ?</p>
<ul>
<li><strong>Je raconte :</strong> Inès achète des cahiers et un stylo, on cherche le prix total.</li>
<li><strong>La question :</strong> combien paie-t-elle en tout ? On cherche un total.</li>
<li><strong>Schéma :</strong> [2 €][2 €][2 €] + [4 €].</li>
<li><strong>Calcul :</strong> 3 × 2 = 6, puis 6 + 4 = 10.</li>
<li><strong>Phrase réponse :</strong> Inès paie 10 € en tout.</li>
</ul>

<h2>Le piège des « mots-indices »</h2>
<p>Beaucoup d'élèves cherchent un mot dans l'énoncé : « en tout » = addition, « de plus » = addition… Mais ça ne marche pas toujours !</p>
<p><strong>Exemple :</strong> Léa a 12 billes. Elle a 5 billes <strong>de plus</strong> que Tom. Combien Tom a-t-il de billes ?</p>
<p>Ici, il ne faut pas faire 12 + 5 ! Léa en a plus que Tom, donc Tom en a <strong>moins</strong> : 12 − 5 = <strong>7</strong>. Tom a 7 billes.</p>
<div class="g-warn"><strong>Retiens :</strong> ne cherche pas un mot, comprends l'histoire. Le schéma t'aide à ne pas tomber dans le piège.</div>

<h2>Quelle opération choisir ?</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Dans l'histoire…</th><th>Opération</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>On réunit, on ajoute</td><td>Addition</td><td>8 filles et 7 garçons : 8 + 7 = 15 élèves</td></tr>
<tr><td>On enlève, on compare, on cherche un écart</td><td>Soustraction</td><td>Il avait 20 €, il dépense 6 € : 20 − 6 = 14 €</td></tr>
<tr><td>On répète la même quantité plusieurs fois</td><td>Multiplication</td><td>4 paquets de 6 œufs : 4 × 6 = 24 œufs</td></tr>
<tr><td>On partage en parts égales, ou on fait des groupes</td><td>Division</td><td>24 bonbons pour 4 enfants : 24 ÷ 4 = 6 bonbons chacun</td></tr>
</tbody></table></div>

<h2>Je vérifie mon résultat</h2>
<ul>
<li><strong>Ordre de grandeur :</strong> un enfant ne mesure pas 15 m, un trajet en bus ne dure pas 3 secondes.</li>
<li><strong>Opération inverse :</strong> si 24 ÷ 4 = 6, alors 6 × 4 doit faire 24.</li>
<li><strong>Relis la question :</strong> as-tu bien répondu à ce qu'on demande (et pas à une étape intermédiaire) ?</li>
</ul>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="problemes-cp.html">Problèmes CP<small>Ajouter, enlever</small></a>
<a href="problemes-ce1.html">Problèmes CE1<small>Plus, moins, partager</small></a>
<a href="problemes.html">Problèmes CE2<small>Plusieurs étapes</small></a>
<a href="problemes-cm1.html">Problèmes CM1<small>Combien de plus, de moins</small></a>
<a href="problemes-cm2.html">Problèmes CM2<small>Durées, proportionnalité</small></a>
</div>
<p>À imprimer : la <a href="ressources.html">fiche méthode « Résoudre un problème en 5 étapes »</a>, à garder dans ta trousse ou ton classeur.</p>
""",
    faq=[
        ("Comment savoir quelle opération faire dans un problème ?", "Raconte l'histoire avec tes mots et fais un schéma. On additionne quand on réunit, on soustrait quand on enlève ou qu'on compare, on multiplie quand on répète la même quantité, on divise quand on partage en parts égales."),
        ("Pourquoi faut-il écrire une phrase réponse ?", "Elle oblige à vérifier qu'on a bien répondu à la question posée, avec la bonne unité. C'est aussi ce que demande l'enseignant."),
        ("Mon enfant comprend les calculs mais pas les problèmes, que faire ?", "C'est très fréquent : la difficulté est souvent la lecture de l'énoncé. Faites-lui raconter l'histoire sans les nombres, puis dessiner un schéma, avant tout calcul."),
    ],
    cta=[('problemes-cm1.html', 'Exercices problèmes CM1', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche méthode à imprimer', 'Gratuite'),
         ('aide.html', "Toute l'aide aux élèves", 'Fractions, tables…')],
    sources=['programmes'],
))

# ════════════════════════════════════════════════════════════════════
# VAGUE 2 — ÉLÈVES : FRANÇAIS
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='homophones-a-a-et-est-son-sont', hub='aide', icon='🔤',
    kicker='Aide élèves · Français',
    title="a ou à, et ou est, son ou sont… : je ne sais jamais lequel écrire !",
    seo_title="Homophones a/à, et/est, son/sont, on/ont : les astuces",
    description="a ou à ? et ou est ? son ou sont ? on ou ont ? ou ou où ? ces ou ses ? Une astuce simple pour chaque homophone, des exemples et des exercices corrigés.",
    intro="Ces mots se prononcent pareil mais ne s'écrivent pas pareil. Bonne nouvelle : pour chacun, il existe un petit test qui marche presque toujours. Il suffit de remplacer le mot.",
    minutes=5,
    tldr=[
        "<strong>a / à</strong> : si tu peux dire « avait », c'est <strong>a</strong> (verbe avoir).",
        "<strong>et / est</strong> : si tu peux dire « était », c'est <strong>est</strong> ; si tu peux dire « et puis », c'est <strong>et</strong>.",
        "<strong>son / sont</strong> : si tu peux dire « étaient », c'est <strong>sont</strong> ; si tu peux dire « mon », c'est <strong>son</strong>.",
        "<strong>on / ont</strong> : si tu peux dire « avaient », c'est <strong>ont</strong> ; si tu peux dire « il », c'est <strong>on</strong>.",
        "<strong>ou / où</strong> : si tu peux dire « ou bien », c'est <strong>ou</strong> ; si on parle d'un lieu ou d'un moment, c'est <strong>où</strong>.",
    ],
    body="""
<h2>La méthode : je remplace</h2>
<p>Quand tu hésites, <strong>remplace le mot</strong> par un autre mot qui ne se prononce pas pareil. Si la phrase a encore du sens, tu as trouvé. Pour <strong>a</strong>, <strong>est</strong>, <strong>sont</strong> et <strong>ont</strong>, ce sont des verbes : on met le verbe être ou avoir à l'imparfait (avait, était, étaient, avaient).</p>

<h2>a ou à ?</h2>
<p><strong>a</strong> est le verbe avoir. Je peux le remplacer par <strong>avait</strong>.</p>
<ul>
<li>Léo <strong>a</strong> un vélo. → Léo <em>avait</em> un vélo. ✔ Donc « a ».</li>
<li>Il va <strong>à</strong> la piscine. → Il va <em>avait</em> la piscine. ✘ Donc « à ».</li>
</ul>

<h2>et ou est ?</h2>
<p><strong>est</strong> est le verbe être : je peux dire <strong>était</strong>. <strong>et</strong> relie deux mots : je peux dire <strong>et puis</strong>.</p>
<ul>
<li>Le chat <strong>est</strong> noir. → Le chat <em>était</em> noir. ✔</li>
<li>Un chat <strong>et</strong> un chien. → Un chat <em>et puis</em> un chien. ✔</li>
</ul>

<h2>son ou sont ?</h2>
<p><strong>sont</strong> est le verbe être : je peux dire <strong>étaient</strong>. <strong>son</strong> veut dire « à lui » ou « à elle » : je peux dire <strong>mon</strong>.</p>
<ul>
<li>Les enfants <strong>sont</strong> contents. → Les enfants <em>étaient</em> contents. ✔</li>
<li>Elle range <strong>son</strong> cartable. → Elle range <em>mon</em> cartable. ✔</li>
</ul>

<h2>on ou ont ?</h2>
<p><strong>ont</strong> est le verbe avoir : je peux dire <strong>avaient</strong>. <strong>on</strong> est un pronom, comme « il » : je peux dire <strong>il</strong>.</p>
<ul>
<li>Mes amis <strong>ont</strong> gagné. → Mes amis <em>avaient</em> gagné. ✔</li>
<li><strong>On</strong> joue dehors. → <em>Il</em> joue dehors. ✔</li>
</ul>

<h2>ou ou où ?</h2>
<p><strong>ou</strong> propose un choix : je peux dire <strong>ou bien</strong>. <strong>où</strong> (avec un accent) indique un lieu ou un moment.</p>
<ul>
<li>Tu veux une pomme <strong>ou</strong> une poire ? → une pomme <em>ou bien</em> une poire ✔</li>
<li><strong>Où</strong> habites-tu ? → on parle d'un lieu ✔</li>
</ul>

<h2>ces ou ses ?</h2>
<p><strong>ses</strong> veut dire « à lui » ou « à elle » : je peux dire <strong>mes</strong>. <strong>ces</strong> montre quelque chose : je peux ajouter <strong>-là</strong> après le nom.</p>
<ul>
<li>Tom a perdu <strong>ses</strong> clés. → Tom a perdu <em>mes</em> clés ✔ (ce sont les clés de Tom)</li>
<li>Regarde <strong>ces</strong> oiseaux ! → ces oiseaux<em>-là</em> ✔</li>
</ul>

<h2>Le tableau à retenir</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Homophones</th><th>Je remplace par…</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>a / à</td><td><strong>avait</strong> → a</td><td>Il a faim. Il va à l'école.</td></tr>
<tr><td>est / et</td><td><strong>était</strong> → est · <strong>et puis</strong> → et</td><td>Il est grand et fort.</td></tr>
<tr><td>sont / son</td><td><strong>étaient</strong> → sont · <strong>mon</strong> → son</td><td>Ils sont avec son frère.</td></tr>
<tr><td>ont / on</td><td><strong>avaient</strong> → ont · <strong>il</strong> → on</td><td>On dit qu'ils ont raison.</td></tr>
<tr><td>ou / où</td><td><strong>ou bien</strong> → ou · lieu, moment → où</td><td>Où vas-tu, à pied ou à vélo ?</td></tr>
<tr><td>ses / ces</td><td><strong>mes</strong> → ses · <strong>…-là</strong> → ces</td><td>Ces livres sont ses livres.</td></tr>
</tbody></table></div>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="orthographe-ce1.html">Orthographe CE1<small>a/à, et/est, on/ont, son/sont</small></a>
<a href="orthographe-ce2.html">Orthographe CE2<small>Exercices corrigés</small></a>
<a href="orthographe-cm1.html">Orthographe CM1<small>Exercices corrigés</small></a>
<a href="orthographe-cm2.html">Orthographe CM2<small>ces, ses, c'est, s'est…</small></a>
</div>
<p>Leçons : <a href="cours-orthographe-ce1.html">cours CE1</a> · <a href="cours-orthographe-ce2.html">cours CE2</a> · <a href="cours-orthographe-cm1.html">cours CM1</a>. Sur papier : la <a href="ressources.html">fiche d'exercices d'homophones avec corrigé</a>.</p>
""",
    faq=[
        ("Comment savoir si on écrit a ou à ?", "Remplace par « avait ». Si la phrase a du sens, écris « a » sans accent (c'est le verbe avoir). Sinon, écris « à »."),
        ("Quelle est la différence entre et et est ?", "« est » est le verbe être : on peut le remplacer par « était ». « et » relie deux mots ou deux idées : on peut le remplacer par « et puis »."),
        ("En quelle classe apprend-on les homophones ?", "Les premiers homophones (a/à, et/est, on/ont, son/sont) sont travaillés dès le CE1 et revus jusqu'au CM2. D'autres, comme ces/ses ou c'est/s'est, viennent ensuite."),
    ],
    cta=[('orthographe-ce1.html', 'Exercices orthographe CE1', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche homophones à imprimer', 'Avec corrigé'),
         ('aide.html', "Toute l'aide aux élèves", 'Maths et français')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='accord-du-participe-passe', hub='aide', icon='✍️',
    kicker='Aide élèves · Français',
    title="L'accord du participe passé : la règle expliquée simplement",
    seo_title="Accord du participe passé : la règle simple",
    description="Avec être, avec avoir, COD placé avant : l'accord du participe passé expliqué pas à pas, avec la méthode des questions, les pièges (é ou er ?) et des exercices corrigés.",
    intro="« Elles sont parties » mais « elles ont mangé » : pourquoi un -es d'un côté et rien de l'autre ? Tout dépend de l'auxiliaire. Voici la règle en trois cas, et la méthode pour ne plus se tromper.",
    minutes=6,
    tldr=[
        "Avec <strong>être</strong> : le participe passé s'accorde avec le <strong>sujet</strong> (elles sont parti<strong>es</strong>).",
        "Avec <strong>avoir</strong> : il ne s'accorde <strong>pas</strong> avec le sujet (elles ont mang<strong>é</strong>).",
        "Avec avoir, il s'accorde avec le <strong>COD s'il est placé avant</strong> le verbe (les pommes que j'ai mang<strong>ées</strong>).",
        "é ou er ? Remplace par un verbe comme <strong>vendre</strong> : vendu → é ; vendre → er.",
    ],
    body="""
<h2>C'est quoi, un participe passé ?</h2>
<p>C'est la forme du verbe qu'on utilise dans les temps composés, comme le passé composé : j'ai <strong>chanté</strong>, il est <strong>venu</strong>, nous avons <strong>fini</strong>. Il est souvent précédé d'un <strong>auxiliaire</strong> : <strong>être</strong> ou <strong>avoir</strong>.</p>

<h2>Cas 1 : avec l'auxiliaire être</h2>
<p>Le participe passé s'accorde <strong>avec le sujet</strong>, comme un adjectif (sauf certains verbes pronominaux, comme « elles se sont lavé les mains », vus au collège).</p>
<ul>
<li>Le train est arriv<strong>é</strong>. (masculin singulier)</li>
<li>La fusée est parti<strong>e</strong>. (féminin singulier : + e)</li>
<li>Les garçons sont tomb<strong>és</strong>. (masculin pluriel : + s)</li>
<li>Mes sœurs sont venu<strong>es</strong>. (féminin pluriel : + es)</li>
</ul>
<div class="g-tip"><strong>Méthode :</strong> je cherche le sujet en posant la question « Qui est-ce qui… ? ». « Qui est-ce qui est parti ? » → <em>la fusée</em> → féminin singulier → parti<strong>e</strong>.</div>

<h2>Cas 2 : avec l'auxiliaire avoir</h2>
<p>Le participe passé <strong>ne s'accorde jamais avec le sujet</strong>.</p>
<ul>
<li>Elle a mang<strong>é</strong>. · Ils ont jou<strong>é</strong>. · Mes cousines ont dans<strong>é</strong>.</li>
</ul>

<h2>Cas 3 : avec avoir, quand le COD est placé avant</h2>
<p>C'est le cas le plus difficile, étudié surtout au collège. Avec avoir, le participe passé s'accorde avec le <strong>complément d'objet direct (COD)</strong>, mais <strong>seulement s'il est placé avant</strong> le verbe.</p>
<ul>
<li>J'ai mangé <strong>les pommes</strong>. → le COD est après : pas d'accord → mang<strong>é</strong>.</li>
<li><strong>Les pommes</strong> que j'ai mang<strong>ées</strong> étaient bonnes. → « que » remplace « les pommes », placé avant : accord → mang<strong>ées</strong>.</li>
<li>Ces fleurs, je <strong>les</strong> ai cueilli<strong>es</strong>. → « les » remplace « ces fleurs », placé avant : accord.</li>
</ul>
<div class="g-tip"><strong>Méthode :</strong> je pose la question « quoi ? » ou « qui ? » après le verbe. « J'ai mangé quoi ? » → les pommes. Puis je regarde : le COD est-il <strong>avant</strong> ou <strong>après</strong> le verbe ?</div>

<h2>Le piège : é ou er ?</h2>
<p>Les verbes en -er ont un participe passé en <strong>-é</strong> (chanté) et un infinitif en <strong>-er</strong> (chanter). À l'oral, c'est pareil ! Pour choisir, remplace par un verbe comme <strong>vendre</strong> (ou prendre, mordre) :</p>
<ul>
<li>Il a <strong>mangé</strong>. → Il a <em>vendu</em>. ✔ participe passé → <strong>é</strong></li>
<li>Il va <strong>manger</strong>. → Il va <em>vendre</em>. ✔ infinitif → <strong>er</strong></li>
</ul>

<h2>Le résumé</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Auxiliaire</th><th>Le participe passé s'accorde avec…</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>être</td><td>le sujet</td><td>Elles sont arrivées.</td></tr>
<tr><td>avoir</td><td>ne s'accorde pas (jamais avec le sujet)</td><td>Elles ont chanté.</td></tr>
<tr><td>avoir + COD placé avant</td><td>le COD</td><td>La chanson qu'elles ont chantée.</td></tr>
</tbody></table></div>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="orthographe-cm2.html">Orthographe CM2<small>Participe passé avec être et avoir</small></a>
<a href="orthographe-6e.html">Orthographe 6e<small>COD placé avant, pronoms</small></a>
<a href="conjugaison-cm1.html">Conjugaison CM1<small>Passé composé avec être</small></a>
<a href="cours-orthographe-cm2.html">Leçon d'orthographe CM2<small>À relire avant les exercices</small></a>
</div>
""",
    faq=[
        ("Quand accorder le participe passé avec avoir ?", "Seulement quand le complément d'objet direct (COD) est placé avant le verbe, souvent sous la forme « que », « l' », « la » ou « les ». Sinon, on ne l'accorde pas."),
        ("Pourquoi écrit-on « elles sont parties » mais « elles ont mangé » ?", "Avec l'auxiliaire être, le participe passé s'accorde avec le sujet (elles → parties). Avec avoir, il ne s'accorde pas avec le sujet."),
        ("Comment savoir s'il faut écrire é ou er ?", "Remplace le verbe par « vendre » : si tu dirais « vendu », écris -é ; si tu dirais « vendre », écris -er."),
    ],
    cta=[('orthographe-cm2.html', 'Exercices orthographe CM2', 'Corrigés tout de suite'),
         ('homophones-a-a-et-est-son-sont.html', 'Les homophones', 'a/à, et/est, son/sont…'),
         ('aide.html', "Toute l'aide aux élèves", 'Maths et français')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='conjuguer-au-passe-compose', hub='aide', icon='⏪',
    kicker='Aide élèves · Français',
    title="Conjuguer au passé composé : être ou avoir ? La méthode simple",
    seo_title="Conjuguer au passé composé : être ou avoir ?",
    description="Conjuguer au passé composé sans se tromper : choisir être ou avoir, trouver le participe passé (é, i, u…), accorder, éviter « j'ai tombé ». Exercices corrigés.",
    intro="« J'ai tombé » ou « je suis tombé » ? « Il a pris » ou « il a prit » ? Le passé composé se construit toujours de la même façon, avec deux mots. Il suffit de choisir le bon auxiliaire et le bon participe passé. On y va étape par étape.",
    minutes=6,
    updated='2026-12-02', updated_fr='2 décembre 2026',
    tldr=[
        "Passé composé = <strong>auxiliaire avoir ou être au présent</strong> + <strong>participe passé</strong> : j'<strong>ai</strong> chant<strong>é</strong>, je <strong>suis</strong> parti.",
        "La plupart des verbes se conjuguent avec <strong>avoir</strong>. <strong>Être</strong> sert pour certains verbes de mouvement ou de changement (aller, venir, partir, tomber, naître…) et pour les verbes comme <em>se lever</em>.",
        "Participe passé : <strong>-é</strong> pour les verbes en -er (chanté), <strong>-i</strong> pour les verbes comme finir (fini), et des formes à apprendre pour les autres (pris, fait, venu, vu…).",
        "Avec <strong>être</strong>, le participe passé s'accorde avec le sujet : elle est parti<strong>e</strong>, ils sont venu<strong>s</strong>.",
        "À la forme négative, <em>ne… pas</em> entoure l'auxiliaire : je <strong>n'</strong>ai <strong>pas</strong> fini.",
    ],
    body=f"""
<h2>C'est quoi, le passé composé ?</h2>
<p>C'est un temps qu'on utilise très souvent pour raconter ce qui s'est passé : « Hier, j'<strong>ai joué</strong> au foot. » « Ce matin, je <strong>suis arrivé</strong> en retard. »</p>
<p>Il est toujours formé de <strong>deux mots</strong> :</p>
<ul>
<li>l'<strong>auxiliaire</strong> avoir ou être, conjugué au <strong>présent</strong> (j'ai, tu as… ou je suis, tu es…) ;</li>
<li>le <strong>participe passé</strong> du verbe (chanté, fini, venu, pris…).</li>
</ul>
{quote("Passé composé : auxiliaire avoir/être conjugué au présent + participe passé se terminant par « é », « i », « u »...", "Éduscol, fiche des évaluations nationales de début de CM2, 2026")}
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Avec avoir : chanter</th><th>Avec être : partir</th></tr></thead>
<tbody>
<tr><td>j'ai chanté</td><td>je suis parti(e)</td></tr>
<tr><td>tu as chanté</td><td>tu es parti(e)</td></tr>
<tr><td>il / elle a chanté</td><td>il est parti / elle est partie</td></tr>
<tr><td>nous avons chanté</td><td>nous sommes parti(e)s</td></tr>
<tr><td>vous avez chanté</td><td>vous êtes parti(e)s</td></tr>
<tr><td>ils / elles ont chanté</td><td>ils sont partis / elles sont parties</td></tr>
</tbody></table></div>
<p>Si tu ne connais pas encore par cœur le présent de être et de avoir, commence par là : c'est la moitié du travail.</p>

<h2>Être ou avoir : comment choisir ?</h2>
<p>Bonne nouvelle : <strong>avoir est l'auxiliaire le plus utilisé</strong>. J'ai mangé, tu as fini, il a pris, nous avons vu…</p>
<p>On utilise <strong>être</strong> dans deux cas :</p>
<ul>
<li>avec certains verbes qui expriment un <strong>mouvement</strong> ou un <strong>changement</strong>, comme : aller, arriver, devenir, entrer, mourir, naître, partir, rester, sortir, tomber, venir ;</li>
<li>avec les verbes qui se conjuguent avec <em>me, te, se</em> (les verbes pronominaux) : je <strong>me suis</strong> levé, tu <strong>t'es</strong> trompé, il <strong>s'est</strong> lavé.</li>
</ul>
<div class="g-tip"><strong>Astuce :</strong> dis la phrase à voix haute. « Je suis tombé » sonne juste, « j'ai tombé » sonne faux. Si tu hésites encore, regarde si le verbe fait partie de la liste ci-dessus.</div>
<p>Et les verbes être et avoir eux-mêmes ? Ils se conjuguent tous les deux avec <strong>avoir</strong> : j'<strong>ai été</strong> malade, j'<strong>ai eu</strong> peur.</p>
<div class="g-warn"><strong>Piège :</strong> quelques verbes peuvent prendre les deux auxiliaires. Quand on peut poser la question « quoi ? » juste après le verbe (il a un complément d'objet direct), on prend <strong>avoir</strong>. Le soleil <strong>est</strong> sorti. Mais : j'<strong>ai</strong> sorti le chien (j'ai sorti quoi ? le chien). De même : je <strong>suis</strong> monté au grenier, mais j'<strong>ai</strong> monté la valise.</div>

<h2>Comment trouver le participe passé ?</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Le verbe</th><th>Le participe passé</th><th>Exemples</th></tr></thead>
<tbody>
<tr><td>Verbes en -er (1er groupe), et aussi aller</td><td>finit par <strong>-é</strong></td><td>chanter → chanté · jouer → joué · aller → allé</td></tr>
<tr><td>Verbes en -ir comme finir (nous fin<strong>issons</strong>) : 2e groupe</td><td>finit par <strong>-i</strong></td><td>finir → fini · choisir → choisi · grandir → grandi</td></tr>
<tr><td>Les autres verbes (3e groupe)</td><td>à apprendre</td><td>venir → venu · voir → vu · pouvoir → pu · vouloir → voulu · partir → parti · prendre → pris · dire → dit · faire → fait</td></tr>
<tr><td>être et avoir</td><td>à apprendre</td><td>être → été · avoir → eu</td></tr>
</tbody></table></div>
<div class="g-tip"><strong>Astuce pour la dernière lettre :</strong> mets le participe passé au féminin. Une leçon apprise → pris avec un <strong>s</strong>. Une chose faite → fait avec un <strong>t</strong>. Une phrase dite → dit avec un <strong>t</strong>. Une histoire finie → fini, sans lettre muette.</div>
<p><strong>-é ou -er ?</strong> Après l'auxiliaire, on écrit le participe passé, jamais l'infinitif. Pour vérifier, remplace par un verbe comme <em>venir</em> : « je suis venu » ✔, donc « je suis tomb<strong>é</strong> ». La méthode complète est dans notre guide sur <a href="accord-du-participe-passe.html">l'accord du participe passé</a>.</p>

<h2>Faut-il accorder le participe passé ?</h2>
<p><strong>Avec être</strong>, le participe passé s'accorde avec le sujet, comme un adjectif :</p>
<ul>
<li>Léo est venu. · Léa est venu<strong>e</strong>.</li>
<li>Les garçons sont venu<strong>s</strong>. · Les filles sont venu<strong>es</strong>.</li>
</ul>
<div class="g-warn"><strong>Attention :</strong> quand une fille écrit « je », elle accorde au féminin : « je suis tombé<strong>e</strong> », « je suis arrivé<strong>e</strong> ».</div>
<p><strong>Avec avoir</strong>, le participe passé ne s'accorde <strong>pas avec le sujet</strong> : les filles ont jou<strong>é</strong>. Il existe un cas particulier, quand le complément d'objet direct est placé avant le verbe (« la pomme que j'ai mangée ») : il est étudié surtout à partir du CM2 et tout est expliqué dans <a href="accord-du-participe-passe.html">notre guide sur l'accord du participe passé</a>. Pour les verbes avec <em>me, te, se</em>, l'accord a aussi des cas particuliers, que tu étudieras plus tard.</p>

<h2>Et à la forme négative ?</h2>
<p><em>Ne… pas</em> se place <strong>autour de l'auxiliaire</strong>, pas autour du participe passé :</p>
<ul>
<li>Je <strong>n'</strong>ai <strong>pas</strong> fini. (et non « je n'ai fini pas »)</li>
<li>Elle <strong>n'</strong>est <strong>pas</strong> venue.</li>
<li>Nous <strong>n'</strong>avons <strong>jamais</strong> vu la mer.</li>
</ul>

<h2>Les erreurs à éviter</h2>
<p>Lors des évaluations nationales de début de CM2, les élèves devaient conjuguer « tomber » au passé composé avec « je ». Parmi les réponses fausses relevées dans la fiche du ministère, on trouve :</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Réponse fausse</th><th>Pourquoi c'est faux</th><th>La bonne réponse</th></tr></thead>
<tbody>
<tr><td>j'ai tombé</td><td>tomber se conjugue avec <strong>être</strong></td><td>je suis tombé(e)</td></tr>
<tr><td>je suis tomber</td><td>c'est l'infinitif, pas le participe passé</td><td>je suis tombé(e)</td></tr>
<tr><td>je tombais</td><td>c'est l'imparfait, en un seul mot</td><td>je suis tombé(e)</td></tr>
</tbody></table></div>
<p>Un autre piège : écrire « il a pri<strong>t</strong> » ou « il a fini<strong>t</strong> ». Le participe passé de prendre est <strong>pris</strong> (une leçon apprise), celui de finir est <strong>fini</strong> (une histoire finie).</p>

<h2>Passé composé ou imparfait ?</h2>
<p>Les deux parlent du passé, mais pas de la même façon. Pour les distinguer, la fiche du ministère donne ce repère :</p>
{quote("L'imparfait est le temps de la description, de la durée de l'action dans le passé. Le passé composé évoque des événements plus brefs et récents…", "Éduscol, fiche des évaluations nationales de début de CM2, 2026")}
<p>Exemple : « Il <strong>pleuvait</strong> (description) quand je <strong>suis sorti</strong> (un événement). » Retiens aussi la forme : l'imparfait s'écrit en <strong>un seul mot</strong>, le passé composé en <strong>deux mots</strong>.</p>

<h2>En quelle classe apprend-on le passé composé ?</h2>
<p>D'après les programmes officiels de français :</p>
<ul>
<li><strong>au CE1</strong>, on apprend le passé composé de être, de avoir et des verbes du 1er groupe ;</li>
<li><strong>au CE2</strong>, on ajoute des verbes irréguliers très courants : faire, aller, dire, venir, pouvoir, voir, vouloir, prendre ;</li>
<li><strong>au CM1</strong>, on ajoute les verbes du 2e groupe (comme finir), on apprend la forme négative et l'accord du participe passé avec être ;</li>
<li><strong>au CM2 et en 6e</strong>, on consolide les temps composés et on étudie l'accord avec le complément d'objet direct quand l'auxiliaire est avoir.</li>
</ul>
{quote("Connaître la composition du passé composé en deux parties (auxiliaire + participe passé) ; retrouver la forme infinitive du verbe", "Programme de français du cycle 3, objectifs du CM1, Bulletin officiel n° 16 du 17 avril 2025")}

<h2>Je m'entraîne</h2>
<p>Choisis ta classe. Relis la leçon si tu as un doute, puis fais les exercices : la correction est immédiate.</p>
<div class="g-cta">
<a href="conjugaison-ce1.html">Conjugaison CE1<small>Passé composé avec être</small></a>
<a href="conjugaison-ce2.html">Conjugaison CE2<small>Passé composé avec avoir</small></a>
<a href="conjugaison-cm1.html">Conjugaison CM1<small>Auxiliaire avoir ou être ?</small></a>
<a href="conjugaison-cm2.html">Conjugaison CM2<small>Reconnaître les temps</small></a>
</div>
<p>Leçons : <a href="cours-conjugaison-ce2.html">cours CE2</a> · <a href="cours-conjugaison-cm1.html">cours CM1</a> · <a href="cours-conjugaison-6e.html">cours 6e</a>. Tu confonds aussi <em>a</em> et <em>à</em> ? Lis <a href="homophones-a-a-et-est-son-sont.html">notre guide des homophones</a>.</p>
""",
    faq=[
        ("Comment savoir si un verbe se conjugue avec être ou avoir au passé composé ?", "La plupart des verbes se conjuguent avec avoir. On utilise être avec certains verbes de mouvement ou de changement (aller, arriver, devenir, entrer, mourir, naître, partir, rester, sortir, tomber, venir) et avec les verbes pronominaux comme se lever. Dire la phrase à voix haute aide souvent."),
        ("Pourquoi écrit-on « elle est partie » mais « elle a mangé » ?", "Avec l'auxiliaire être, le participe passé s'accorde avec le sujet (elle → partie). Avec avoir, il ne s'accorde pas avec le sujet (elle a mangé)."),
        ("Comment savoir comment se termine le participe passé de prendre, faire ou dire ?", "Mets-le au féminin : une leçon apprise, une chose faite, une phrase dite. On entend le s ou le t, donc on écrit pris, fait, dit."),
        ("Quelle est la différence entre le passé composé et l'imparfait ?", "Le passé composé s'écrit en deux mots (j'ai joué) et raconte un événement. L'imparfait s'écrit en un seul mot (je jouais) et sert plutôt à décrire ou à dire qu'une action durait."),
    ],
    cta=[('conjugaison-cm1.html', 'Exercices conjugaison CM1', 'Corrigés tout de suite'),
         ('accord-du-participe-passe.html', "L'accord du participe passé", 'Être, avoir, COD placé avant'),
         ('aide.html', "Toute l'aide aux élèves", 'Maths et français')],
    sources=['prog_c2_fr', 'prog_c3_fr', 'eval_cm2_conj', 'oqlf_aux'],
))

ARTICLES.append(dict(
    slug='homophones-ce-se-c-est-s-est', hub='aide', icon='🔀',
    kicker='Aide élèves · Français',
    title="ce ou se ? c'est, s'est ou sait ? Les astuces pour ne plus te tromper",
    seo_title="Homophones ce/se, c'est/s'est/sait : les astuces",
    description="Ce ou se ? C'est, s'est ou sait ? Une astuce de remplacement pour chaque homophone, des exemples, les erreurs fréquentes et des exercices corrigés (CE2-6e).",
    intro="« Il ce lave » ou « il se lave » ? « Il c'est trompé » ou « il s'est trompé » ? Ces mots se prononcent pareil, mais ils n'ont pas le même rôle dans la phrase. Pour chacun, un petit test de remplacement te donne la réponse.",
    minutes=5,
    updated='2026-12-30', updated_fr='30 décembre 2026',
    tldr=[
        "<strong>se</strong> est toujours devant un <strong>verbe</strong> : si tu mets « je » à la place du sujet, il devient <strong>me</strong> (il se lave → je me lave).",
        "<strong>ce</strong> est devant un <strong>nom</strong> (ce chien, tu peux dire « ce chien-là ») ou devant <strong>qui, que, être</strong> (ce que je veux, c'est…).",
        "<strong>c'est</strong> : tu peux dire <strong>cela est</strong> ou <strong>c'était</strong> (c'est mon ami → c'était mon ami).",
        "<strong>s'est</strong> : il est suivi d'un participe passé, et avec « je » il devient <strong>me suis</strong> (il s'est trompé → je me suis trompé).",
        "<strong>sait / sais</strong> : c'est le verbe <strong>savoir</strong> ; tu peux dire <strong>savait / savais</strong> (elle sait nager → elle savait nager).",
    ],
    body=f"""
<h2>La méthode : je remplace</h2>
<p>Comme pour <a href="homophones-a-a-et-est-son-sont.html">a/à, et/est ou son/sont</a>, quand tu hésites, <strong>remplace le mot</strong> par un autre. Si la phrase garde son sens, tu as trouvé. Remplacer un mot pour mieux comprendre la phrase, c'est une « manipulation » que le programme de CM1 demande d'apprendre.</p>
<p>Il y a deux tests à connaître :</p>
<ul>
<li><strong>le test du « je »</strong> : tu mets « je » à la place du sujet. Si le petit mot devient <strong>me</strong>, c'est <strong>se</strong> (ou <strong>s'</strong>) ;</li>
<li><strong>le test du « cela »</strong> : si tu peux dire « cela est » ou « c'était », c'est <strong>c'est</strong>.</li>
</ul>

<h2>ce ou se ?</h2>
<p><strong>se</strong> est un pronom qui va toujours avec un <strong>verbe</strong>, comme dans <em>se laver</em>, <em>se lever</em>, <em>se promener</em>. Il change selon la personne : je <strong>me</strong> lave, tu <strong>te</strong> laves, il <strong>se</strong> lave.</p>
<ul>
<li>Le chat <strong>se</strong> cache sous le lit. → Je <em>me</em> cache sous le lit. ✔ Donc « se ».</li>
<li>Les enfants <strong>se</strong> lèvent tôt. → Je <em>me</em> lève tôt. ✔ Donc « se ».</li>
</ul>
<p><strong>ce</strong> sert à montrer ou à désigner quelque chose. On le trouve :</p>
<ul>
<li><strong>devant un nom</strong> : <strong>ce</strong> chien, <strong>ce</strong> matin, <strong>ce</strong> petit chat. Tu peux ajouter <strong>-là</strong> après le nom : <em>ce chien-là</em> ✔ ;</li>
<li><strong>devant qui, que ou le verbe être</strong> : <strong>ce</strong> qui compte, <strong>ce</strong> que je veux, <strong>c'</strong>est beau.</li>
</ul>
<div class="g-tip"><strong>Pour t'en souvenir :</strong> devant un nom, <strong>ce</strong> a deux cousins. Devant un nom masculin qui commence par une voyelle, on écrit <strong>cet</strong> (cet arbre) ; devant un nom féminin, <strong>cette</strong> (cette fleur). Si tu peux dire « cette » en changeant le nom, c'est bien <strong>ce</strong> : ce garçon → cette fille.</div>
<div class="g-warn"><strong>Devant une voyelle, on écrit s' :</strong> « Il <strong>s'</strong>appelle Tom » (je <em>m'</em>appelle Tom ✔). Écrire « il c'appelle » est une erreur fréquente.</div>

<h2>c'est ou s'est ?</h2>
<p><strong>c'est</strong> = <strong>ce</strong> + le verbe être. Tu peux le remplacer par <strong>cela est</strong> ou par <strong>c'était</strong>.</p>
<ul>
<li><strong>C'est</strong> mon meilleur ami. → <em>C'était</em> mon meilleur ami. ✔ Donc « c'est ».</li>
<li><strong>C'est</strong> facile. → <em>Cela est</em> facile. ✔</li>
</ul>
<p><strong>s'est</strong> = <strong>se</strong> + le verbe être. Il sert à former le passé composé des verbes comme <em>se lever</em>, <em>se tromper</em>, <em>se blesser</em>. Il a un sujet devant lui et il est suivi d'un <strong>participe passé</strong>. Avec « je », il devient <strong>me suis</strong>.</p>
<ul>
<li>Léo <strong>s'est</strong> trompé. → Je <em>me suis</em> trompé. ✔ Donc « s'est ».</li>
<li>Elle <strong>s'est</strong> levée tôt. → Je <em>me suis</em> levée tôt. ✔</li>
</ul>
<div class="g-tip"><strong>Et après s'est ?</strong> Le participe passé s'accorde souvent avec le sujet : elle s'est lev<strong>ée</strong>. Il y a des cas particuliers, que tu étudieras plus tard. Pour la règle générale, lis notre guide sur <a href="accord-du-participe-passe.html">l'accord du participe passé</a>.</div>

<h2>Et sait, sais ?</h2>
<p><strong>sait</strong> et <strong>sais</strong> viennent du verbe <strong>savoir</strong>. Tu peux les remplacer par <strong>savait</strong> ou <strong>savais</strong>.</p>
<ul>
<li>Ma sœur <strong>sait</strong> nager. → Ma sœur <em>savait</em> nager. ✔ Donc « sait ».</li>
<li>Je <strong>sais</strong> ma leçon. → Je <em>savais</em> ma leçon. ✔ Donc « sais ».</li>
</ul>
<p>Attention à la dernière lettre : je <strong>sais</strong>, tu <strong>sais</strong> (avec un <strong>s</strong>), mais il, elle, on <strong>sait</strong> (avec un <strong>t</strong>).</p>

<h2>Et au passé : c'était ou s'était ?</h2>
<p>Les mêmes tests marchent à l'imparfait.</p>
<ul>
<li><strong>C'était</strong> facile. → <em>Cela était</em> facile. ✔ Donc « c'était ».</li>
<li>Le chien <strong>s'était</strong> perdu. → Je <em>m'étais</em> perdu. ✔ Donc « s'était ».</li>
</ul>

<h2>Le tableau à retenir</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Homophone</th><th>Le test</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>se / s'</td><td>avec <strong>je</strong>, il devient <strong>me</strong></td><td>Il se lave. Il s'appelle Tom.</td></tr>
<tr><td>ce</td><td>devant un nom : <strong>…-là</strong> ; ou devant qui, que, être</td><td>Ce livre est à moi. Ce que je veux…</td></tr>
<tr><td>c'est</td><td><strong>cela est</strong> ou <strong>c'était</strong></td><td>C'est mon ami.</td></tr>
<tr><td>s'est</td><td>avec <strong>je</strong> : <strong>me suis</strong></td><td>Il s'est trompé.</td></tr>
<tr><td>sait / sais</td><td><strong>savait / savais</strong></td><td>Elle sait lire. Je sais.</td></tr>
</tbody></table></div>
<p>Et pour <strong>ces</strong> et <strong>ses</strong>, qui se prononcent presque pareil : l'astuce (<em>mes</em> ou <em>…-là</em>) est dans <a href="homophones-a-a-et-est-son-sont.html">notre guide des homophones a/à, et/est, son/sont…</a></p>

<h2>Les erreurs fréquentes</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Faux</th><th>Le test</th><th>Juste</th></tr></thead>
<tbody>
<tr><td>Il ce lave.</td><td>je <em>me</em> lave → c'est « se »</td><td>Il se lave.</td></tr>
<tr><td>Il c'est trompé.</td><td>je <em>me suis</em> trompé → c'est « s'est »</td><td>Il s'est trompé.</td></tr>
<tr><td>S'est mon livre.</td><td><em>c'était</em> mon livre → c'est « c'est »</td><td>C'est mon livre.</td></tr>
<tr><td>Il c'est faire du vélo.</td><td>il <em>savait</em> faire du vélo → c'est « sait »</td><td>Il sait faire du vélo.</td></tr>
<tr><td>Se matin, il pleut.</td><td><em>ce</em> matin<em>-là</em> → c'est « ce »</td><td>Ce matin, il pleut.</td></tr>
</tbody></table></div>

<h2>À toi de jouer</h2>
<p>Complète chaque phrase, puis vérifie avec les tests :</p>
<ol class="g-steps">
<li>Tom … est réveillé à 7 heures. <em>(Réponse : s'. Je me suis réveillé.)</em></li>
<li>… gâteau est délicieux. <em>(Réponse : Ce. Ce gâteau-là.)</em></li>
<li>Elle … que … difficile. <em>(Réponse : sait, c'est. Elle savait que c'était difficile.)</em></li>
<li>Les oiseaux … posent sur la branche. <em>(Réponse : se. Je me pose.)</em></li>
</ol>

<h2>En quelle classe apprend-on ces homophones ?</h2>
<p>Au CM1, le programme officiel de français demande d'apprendre à reconnaître les <strong>déterminants démonstratifs</strong> (comme <em>ce</em>, <em>cet</em>, <em>cette</em>) et à distinguer les <strong>pronoms personnels sujets</strong> des <strong>pronoms personnels compléments</strong> (comme <em>me</em>, <em>te</em>, <em>se</em>). Il insiste aussi sur les manipulations, dont le remplacement, qui sont la base de nos astuces :</p>
{quote("Comprendre et utiliser les manipulations syntaxiques […] : déplacement, suppression (ou effacement), substitution (ou remplacement), addition (ou ajout), encadrement", "Programme de français pour le cycle 3, objectifs du CM1, Bulletin officiel n° 16 du 17 avril 2025")}
<p>Sur École Facile, tu trouveras des exercices sur <em>ce/se</em> en CE1 et en CM1, et sur <em>c'est/s'est</em> en CE2, en CM2 et en 6e.</p>

<h2>Je m'entraîne</h2>
<p>Choisis ta classe et fais les exercices : la correction est immédiate.</p>
<div class="g-cta">
<a href="orthographe-ce1.html">Orthographe CE1<small>ce ou se ?</small></a>
<a href="orthographe-ce2.html">Orthographe CE2<small>ces, ses, c'est, s'est</small></a>
<a href="orthographe-cm1.html">Orthographe CM1<small>ce ou se ?</small></a>
<a href="orthographe-cm2.html">Orthographe CM2<small>ces, ses, c'est, s'est</small></a>
<a href="orthographe-6e.html">Orthographe 6e<small>ces, ses, c'est ou s'est ?</small></a>
</div>
<p>Leçons : <a href="cours-orthographe-ce2.html">cours CE2</a> · <a href="cours-orthographe-cm1.html">cours CM1</a> · <a href="cours-orthographe-cm2.html">cours CM2</a>. Sur papier : la <a href="ressources.html">fiche d'exercices d'homophones avec corrigé</a>.</p>
""",
    faq=[
        ("Comment savoir si on écrit ce ou se ?", "Mets « je » à la place du sujet. Si le petit mot devient « me », écris « se » : il se lave → je me lave. Si le mot est devant un nom (ce chien) ou devant qui, que, être (ce que je veux, c'est), écris « ce »."),
        ("Comment ne plus confondre c'est et s'est ?", "Essaie de dire « cela est » ou « c'était » : si ça marche, écris « c'est ». Si, avec « je », le mot devient « me suis » (il s'est trompé → je me suis trompé), écris « s'est »."),
        ("Quand écrit-on sait ?", "« sait » est le verbe savoir avec il, elle ou on : elle sait nager. Tu peux le remplacer par « savait ». Avec je et tu, on écrit « sais »."),
        ("Pourquoi écrit-on « il s'appelle » et pas « il c'appelle » ?", "Parce que c'est le verbe s'appeler : avec « je », on dit « je m'appelle ». Le « s' » est le pronom « se » devant une voyelle."),
    ],
    cta=[('orthographe-cm2.html', 'Exercices orthographe CM2', 'Corrigés tout de suite'),
         ('homophones-a-a-et-est-son-sont.html', 'Les autres homophones', 'a/à, et/est, son/sont, ces/ses…'),
         ('accord-du-participe-passe.html', "L'accord du participe passé", 'Être, avoir, COD placé avant')],
    sources=['prog_c3_fr', 'oqlf_ce_se', 'oqlf_cest_sest'],
))

# ════════════════════════════════════════════════════════════════════
# VAGUE 2 — ÉLÈVES : MATHS
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='poser-une-division', hub='aide', icon='➗',
    kicker='Aide élèves · Maths',
    title="Je n'arrive pas à poser une division : la méthode pas à pas",
    seo_title="Poser une division : méthode pas à pas avec exemples",
    description="Comment poser une division euclidienne : la méthode pas à pas avec un exemple, le piège du zéro au quotient, comment vérifier son résultat et des exercices corrigés.",
    intro="La division posée fait peur parce qu'elle mélange tout : multiplication, soustraction, et beaucoup d'étapes. Mais ce sont toujours les mêmes trois gestes qu'on répète. On les voit ensemble.",
    minutes=6,
    tldr=[
        "On répète toujours 3 gestes : <strong>combien de fois ?</strong> → <strong>je multiplie</strong> → <strong>je soustrais</strong>, puis j'abaisse le chiffre suivant.",
        "Le <strong>reste</strong> doit toujours être <strong>plus petit que le diviseur</strong>.",
        "Piège : après avoir abaissé un chiffre, si le diviseur ne « rentre » pas, on écrit <strong>0 au quotient</strong>.",
        "Pour vérifier : diviseur × quotient + reste = dividende.",
    ],
    body="""
<h2>Les mots de la division</h2>
<p>Dans <strong>157 ÷ 6</strong> : 157 est le <strong>dividende</strong> (ce qu'on partage), 6 est le <strong>diviseur</strong> (en combien on partage). On cherche le <strong>quotient</strong> (le résultat) et le <strong>reste</strong> (ce qui reste quand on ne peut plus partager).</p>
<p>Il faut bien connaître ses <a href="apprendre-les-tables-de-multiplication.html">tables de multiplication</a> : ce sont elles qui servent à chaque étape.</p>

<h2>Exemple pas à pas : 157 ÷ 6</h2>
<ol class="g-steps">
<li><strong>Je prends assez de chiffres.</strong> En 1, combien de fois 6 ? Zéro. Je prends donc <strong>15</strong>.</li>
<li><strong>Combien de fois 6 dans 15 ?</strong> 6 × 2 = 12 et 6 × 3 = 18, c'est trop. Donc <strong>2</strong>. J'écris 2 au quotient.</li>
<li><strong>Je multiplie et je soustrais :</strong> 2 × 6 = 12, et 15 − 12 = <strong>3</strong>. 3 est plus petit que 6 : c'est bon.</li>
<li><strong>J'abaisse le chiffre suivant</strong>, le 7 : j'obtiens <strong>37</strong>.</li>
<li><strong>Combien de fois 6 dans 37 ?</strong> 6 × 6 = 36 et 6 × 7 = 42, c'est trop. Donc <strong>6</strong>. 37 − 36 = <strong>1</strong>.</li>
<li><strong>Il n'y a plus de chiffre à abaisser.</strong> Le quotient est <strong>26</strong>, le reste est <strong>1</strong>.</li>
</ol>
<div class="g-tip"><strong>Je vérifie :</strong> 6 × 26 + 1 = 156 + 1 = <strong>157</strong>. C'est bien le dividende : ma division est juste.</div>

<h2>Le piège du zéro au quotient</h2>
<p>Exemple : <strong>618 ÷ 3</strong>.</p>
<ul>
<li>6 ÷ 3 = <strong>2</strong>, reste 0.</li>
<li>J'abaisse le 1 : en 1, combien de fois 3 ? <strong>0 fois</strong>. J'écris <strong>0</strong> au quotient ! Reste 1.</li>
<li>J'abaisse le 8 : 18 ÷ 3 = <strong>6</strong>, reste 0.</li>
</ul>
<p>Le quotient est <strong>206</strong>, pas 26 ! Vérification : 3 × 206 = 618 ✔.</p>
<div class="g-warn"><strong>Retiens :</strong> chaque fois que tu abaisses un chiffre, tu dois écrire un chiffre au quotient, même si c'est 0.</div>

<h2>Avant de commencer : estimer</h2>
<p>Combien de chiffres aura le quotient ? Pour 157 ÷ 6 : 6 × 10 = 60 et 6 × 100 = 600. 157 est entre les deux, donc le quotient est entre 10 et 100 : il a <strong>2 chiffres</strong>. Si tu trouves 2 ou 260, tu sais tout de suite qu'il y a une erreur.</p>

<h2>Les erreurs fréquentes</h2>
<ul>
<li><strong>Un reste trop grand</strong> (plus grand que le diviseur ou égal à lui) : on pouvait mettre un de plus au quotient.</li>
<li><strong>Oublier le 0</strong> au quotient.</li>
<li><strong>Une erreur de table</strong> : vérifie toujours avec la multiplication à la fin.</li>
</ul>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="division-ce2.html">Division CE2<small>Partager, quotient et reste</small></a>
<a href="multiplication-division-ce2.html">Multiplication et division CE2<small>Exercices corrigés</small></a>
<a href="calcul-pose-cm1.html">Opérations posées CM1<small>Divisions posées</small></a>
<a href="calcul-pose-cm2.html">Opérations posées CM2<small>Diviseur à 2 chiffres</small></a>
</div>
<p>Sur papier : la <a href="ressources.html">fiche de divisions avec corrigé</a>.</p>
""",
    faq=[
        ("Comment vérifier une division ?", "On calcule diviseur × quotient + reste. On doit retrouver le dividende. Et le reste doit être plus petit que le diviseur."),
        ("Pourquoi le reste doit-il être plus petit que le diviseur ?", "Si le reste est plus grand ou égal au diviseur, on peut encore faire une part de plus : le quotient est donc trop petit."),
        ("En quelle classe apprend-on à poser une division ?", "Le sens de la division (partager, faire des groupes) se construit dès le cycle 2. Une première approche de la division posée peut avoir lieu en CE2 ; elle est surtout travaillée en CM1 et en CM2, avec des diviseurs de plus en plus grands."),
    ],
    cta=[('division-ce2.html', 'Exercices division CE2', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche divisions à imprimer', 'Avec corrigé'),
         ('apprendre-les-tables-de-multiplication.html', 'Revoir ses tables', '6 astuces')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='proportionnalite-explication', hub='aide', icon='⚖️',
    kicker='Aide élèves · Maths',
    title="Je ne comprends pas la proportionnalité : l'explication simple",
    seo_title="La proportionnalité expliquée simplement (CM1 à 4e)",
    description="Reconnaître la proportionnalité, passage à l'unité, coefficient, produit en croix, pourcentages, échelles : explications, exemples et exercices corrigés.",
    intro="La proportionnalité est partout : recettes, prix, vitesses, cartes. L'idée de base est simple : si une quantité double, l'autre double aussi. Voici les méthodes pour calculer, de la plus simple à la plus rapide.",
    minutes=6,
    tldr=[
        "Deux grandeurs sont proportionnelles si l'on passe de l'une à l'autre en <strong>multipliant toujours par le même nombre</strong>.",
        "<strong>Passage à l'unité</strong> : je calcule pour 1, puis pour ce qu'on demande.",
        "<strong>Produit en croix</strong> : 4 kg → 10 €, 6 kg → ? : 6 × 10 ÷ 4 = 15 €.",
        "Attention : tout n'est pas proportionnel (âge et taille, taxi avec prix de départ…).",
    ],
    body="""
<h2>Reconnaître une situation de proportionnalité</h2>
<p>3 cahiers coûtent 6 €. Si j'en achète deux fois plus (6 cahiers), je paie deux fois plus (12 €). Le prix est <strong>proportionnel</strong> au nombre de cahiers.</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Nombre de cahiers</th><td>1</td><td>3</td><td>6</td><td>9</td></tr></thead>
<tbody><tr><th>Prix (€)</th><td>2</td><td>6</td><td>12</td><td>18</td></tr></tbody></table></div>
<p>On passe de la première ligne à la deuxième en <strong>multipliant toujours par 2</strong> : 2 est le <strong>coefficient de proportionnalité</strong>.</p>
<div class="g-warn"><strong>Pas proportionnel :</strong> ta taille et ton âge (à 10 ans, tu ne mesures pas deux fois ta taille de 5 ans) ; un taxi qui fait payer un prix de départ en plus du prix au kilomètre.</div>

<h2>Méthode 1 : le passage à l'unité</h2>
<p><strong>Problème :</strong> 3 cahiers coûtent 6 €. Combien coûtent 5 cahiers ?</p>
<ol class="g-steps">
<li>Je calcule le prix d'<strong>un</strong> cahier : 6 ÷ 3 = <strong>2 €</strong>.</li>
<li>Je calcule pour 5 : 5 × 2 = <strong>10 €</strong>.</li>
</ol>

<h2>Méthode 2 : les propriétés (addition, multiplication)</h2>
<ul>
<li>Si 3 cahiers coûtent 6 €, alors <strong>9</strong> cahiers (3 fois plus) coûtent 6 × 3 = <strong>18 €</strong>.</li>
<li>Si 3 cahiers coûtent 6 € et 6 cahiers 12 €, alors <strong>3 + 6 = 9</strong> cahiers coûtent 6 + 12 = <strong>18 €</strong>.</li>
</ul>

<h2>Méthode 3 : le coefficient</h2>
<p>Je cherche par combien on multiplie : 6 ÷ 3 = <strong>2</strong>. Puis je multiplie toutes les quantités par 2 : 7 cahiers → 7 × 2 = 14 €.</p>

<h2>Méthode 4 : le produit en croix (souvent formalisé au collège)</h2>
<p><strong>Problème :</strong> 4 kg de pommes coûtent 10 €. Combien coûtent 6 kg ?</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Masse (kg)</th><td>4</td><td>6</td></tr></thead>
<tbody><tr><th>Prix (€)</th><td>10</td><td>?</td></tr></tbody></table></div>
<p>On multiplie en diagonale les deux nombres connus (6 × 10 = 60), puis on divise par le troisième (60 ÷ 4) : <strong>? = 15 €</strong>.</p>

<h2>Deux cas qu'on retrouve partout</h2>
<h3>Les pourcentages</h3>
<p>« 20 % » veut dire « 20 sur 100 ». 20 % de 50 € : 50 × 20 ÷ 100 = <strong>10 €</strong>. Astuce : 10 % d'un nombre, c'est ce nombre divisé par 10 ; 50 %, c'est la moitié.</p>
<h3>Les échelles</h3>
<p>Une carte à l'échelle 1/100 000 : 1 cm sur la carte représente 100 000 cm en vrai, soit <strong>1 km</strong>. Donc 4 cm sur la carte = 4 km.</p>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="proportionnalite-cm1.html">Proportionnalité CM1<small>Tableaux, recettes</small></a>
<a href="proportionnalite-cm2.html">Proportionnalité CM2<small>Pourcentages, échelles</small></a>
<a href="proportionnalite-6e.html">Proportionnalité 6e<small>Exercices corrigés</small></a>
<a href="proportionnalite-5e.html">Proportionnalité 5e<small>Exercices corrigés</small></a>
<a href="proportionnalite-4e.html">Proportionnalité 4e<small>Pourcentages, coefficients</small></a>
</div>
<p>Leçons : <a href="cours-proportionnalite-cm1.html">cours CM1</a> · <a href="cours-proportionnalite-cm2.html">cours CM2</a> · <a href="cours-proportionnalite-6e.html">cours 6e</a>. Sur papier : la <a href="ressources.html">fiche de proportionnalité avec corrigé</a>.</p>
""",
    faq=[
        ("Comment savoir si un tableau est proportionnel ?", "Divise chaque nombre de la deuxième ligne par le nombre correspondant de la première ligne. Si tu trouves toujours le même résultat, le tableau est proportionnel, et ce résultat est le coefficient."),
        ("Qu'est-ce que le produit en croix ?", "C'est une méthode pour trouver une quatrième valeur dans un tableau de proportionnalité : on multiplie les deux nombres en diagonale, puis on divise par le troisième. Elle peut être vue dès la fin de l'école primaire et est souvent formalisée au collège."),
        ("Comment calculer un pourcentage d'un nombre ?", "On multiplie le nombre par le pourcentage, puis on divise par 100. Par exemple, 30 % de 80 : 80 × 30 ÷ 100 = 24."),
    ],
    cta=[('proportionnalite-cm2.html', 'Exercices proportionnalité CM2', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche proportionnalité', 'Avec corrigé'),
         ('resoudre-un-probleme-de-maths.html', 'Résoudre un problème', 'La méthode en 5 étapes')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='theoreme-de-pythagore', hub='aide', icon='📐',
    kicker='Aide élèves · Maths 4e',
    title="Je ne comprends pas le théorème de Pythagore : explication et méthode",
    seo_title="Théorème de Pythagore expliqué simplement (4e)",
    description="Pythagore expliqué simplement : calculer l'hypoténuse ou un côté de l'angle droit, la réciproque, la rédaction et les erreurs à éviter (4e).",
    intro="Le théorème de Pythagore sert à calculer une longueur dans un triangle rectangle quand on connaît les deux autres. Il tient en une ligne, mais il faut savoir l'utiliser et le rédiger. On y va pas à pas.",
    minutes=6,
    tldr=[
        "Il ne marche <strong>que dans un triangle rectangle</strong>.",
        "Le carré de l'<strong>hypoténuse</strong> (le plus grand côté, en face de l'angle droit) est égal à la somme des carrés des deux autres côtés.",
        "Triangle ABC rectangle en A : <strong>BC² = AB² + AC²</strong>.",
        "Pour trouver une longueur, n'oublie pas la <strong>racine carrée</strong> à la fin.",
    ],
    body="""
<h2>Le théorème</h2>
<p>Dans un triangle <strong>rectangle</strong>, le carré de l'<strong>hypoténuse</strong> est égal à la somme des carrés des deux autres côtés.</p>
<p>Si le triangle ABC est rectangle en A, l'hypoténuse est [BC] (le côté en face de l'angle droit, toujours le plus long) et : <strong>BC² = AB² + AC²</strong>.</p>

<h2>Cas 1 : je cherche l'hypoténuse</h2>
<p><strong>Exemple :</strong> ABC est rectangle en A, AB = 3 cm et AC = 4 cm. Calcule BC.</p>
<ol class="g-steps">
<li><strong>J'écris l'égalité :</strong> le triangle ABC est rectangle en A, donc d'après le théorème de Pythagore : BC² = AB² + AC².</li>
<li><strong>Je remplace :</strong> BC² = 3² + 4² = 9 + 16 = 25.</li>
<li><strong>Je prends la racine carrée :</strong> BC = √25 = <strong>5 cm</strong>.</li>
</ol>

<h2>Cas 2 : je cherche un côté de l'angle droit</h2>
<p><strong>Exemple :</strong> ABC est rectangle en A, BC = 13 cm et AB = 5 cm. Calcule AC.</p>
<ol class="g-steps">
<li>BC² = AB² + AC², donc 13² = 5² + AC².</li>
<li>169 = 25 + AC², donc AC² = 169 − 25 = 144.</li>
<li>AC = √144 = <strong>12 cm</strong>.</li>
</ol>
<div class="g-tip"><strong>Astuce :</strong> pour un côté de l'angle droit, on fait une <strong>soustraction</strong> (le grand carré moins le petit). Pour l'hypoténuse, une <strong>addition</strong>.</div>

<h2>Quand le résultat ne « tombe pas juste »</h2>
<p>AB = 2 cm et AC = 3 cm : BC² = 4 + 9 = 13, donc BC = √13 cm, soit environ <strong>3,6 cm</strong> (arrondi au dixième, avec la touche √ de la calculatrice).</p>

<h2>La réciproque : le triangle est-il rectangle ?</h2>
<p>On compare le carré du <strong>plus grand côté</strong> à la somme des carrés des deux autres.</p>
<ul>
<li>Côtés 6, 8 et 10 cm : 10² = 100 et 6² + 8² = 36 + 64 = 100. C'est égal : d'après la réciproque du théorème de Pythagore, le triangle <strong>est rectangle</strong>, et l'angle droit est en face du plus grand côté.</li>
<li>Côtés 4, 5 et 6 cm : 6² = 36 et 4² + 5² = 16 + 25 = 41. Ce n'est pas égal : le triangle <strong>n'est pas rectangle</strong> (on utilise ici la contraposée du théorème).</li>
</ul>

<h2>Les erreurs fréquentes</h2>
<ul>
<li><strong>Se tromper d'hypoténuse</strong> : c'est le côté en face de l'angle droit, le plus long.</li>
<li><strong>Oublier la racine carrée</strong> à la fin : BC² = 25 ne veut pas dire BC = 25 !</li>
<li><strong>Confondre 3² et 3 × 2</strong> : 3² = 3 × 3 = 9.</li>
<li><strong>Utiliser le théorème dans un triangle qui n'est pas rectangle.</strong></li>
</ul>

<h2>Je m'entraîne</h2>
<div class="g-cta">
<a href="triangles-4e.html">Triangles 4e<small>Pythagore, réciproque, problèmes</small></a>
<a href="puissances-5e.html">Les carrés (5e)<small>Revoir 3², 12²…</small></a>
<a href="programme-4e.html">Programme de 4e<small>Toutes les leçons</small></a>
</div>
<p>Sur papier : la <a href="ressources.html">fiche Pythagore avec corrigé</a>.</p>
""",
    faq=[
        ("Comment reconnaître l'hypoténuse ?", "C'est le côté situé en face de l'angle droit. C'est toujours le plus long côté du triangle rectangle."),
        ("Quelle est la différence entre le théorème de Pythagore et sa réciproque ?", "Le théorème sert à calculer une longueur dans un triangle dont on sait qu'il est rectangle. La réciproque sert à prouver qu'un triangle est rectangle quand on connaît ses trois côtés."),
        ("En quelle classe voit-on le théorème de Pythagore ?", "En général en 4e, dans le programme de géométrie du cycle 4. Il est réutilisé en 3e, notamment avec la trigonométrie."),
    ],
    cta=[('triangles-4e.html', 'Exercices triangles 4e', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche Pythagore à imprimer', 'Avec corrigé'),
         ('aide.html', "Toute l'aide aux élèves", 'Maths et français')],
    sources=['programmes'],
))

ARTICLES.append(dict(
    slug='je-ne-comprends-pas-les-nombres-decimaux', hub='aide', icon='🔟',
    kicker='Aide élèves · Maths',
    title="Je ne comprends pas les nombres décimaux : dixièmes, centièmes et virgule",
    seo_title="Nombres décimaux expliqués simplement (CM1-6e)",
    description="Les nombres décimaux expliqués simplement : dixièmes, centièmes, rôle de la virgule, comparer 2,5 et 2,45 sans se tromper. Pièges et exercices corrigés.",
    intro="2,45 est-il plus grand que 2,5 ? Si tu hésites, tu n'es pas seul. Un nombre décimal, ce n'est pas deux nombres séparés par une virgule : c'est des unités, plus des morceaux d'unité. On reprend tout depuis le début.",
    minutes=6,
    updated='2026-11-18', updated_fr='18 novembre 2026',
    tldr=[
        "Un <strong>dixième</strong>, c'est une unité partagée en 10 parts égales : 1/10 = <strong>0,1</strong>. Un <strong>centième</strong>, c'est un dixième partagé en 10 : 1/100 = <strong>0,01</strong>.",
        "La virgule se place <strong>juste après le chiffre des unités</strong> : dans 35,78, il y a 35 unités, 7 dixièmes et 8 centièmes.",
        "Pour comparer, on compare <strong>rang par rang</strong> : d'abord les unités, puis les dixièmes, puis les centièmes. 2,5 &gt; 2,45 car 5 dixièmes &gt; 4 dixièmes.",
        "Piège : le nombre <strong>le plus long n'est pas forcément le plus grand</strong> (1,9 &lt; 2).",
        "Un zéro <strong>à la fin</strong> ne change rien (2,5 = 2,50), mais un zéro <strong>juste après la virgule</strong>, si (2,05 ≠ 2,5).",
    ],
    body=f"""
<h2>C'est quoi, un dixième et un centième ?</h2>
<p>Prends une unité (une barre de chocolat, 1 mètre, 1 euro…) et partage-la en <strong>10 parts égales</strong> : chaque part est <strong>un dixième</strong>. On l'écrit 1/10 ou <strong>0,1</strong>.</p>
<p>Partage maintenant un dixième en 10 parts égales : chaque petite part est <strong>un centième</strong> de l'unité. On l'écrit 1/100 ou <strong>0,01</strong>. Au CM2, on va encore plus loin : un centième partagé en 10 donne <strong>un millième</strong> (1/1 000 = 0,001).</p>
<ul>
<li>10 dixièmes = 1 unité ;</li>
<li>10 centièmes = 1 dixième ;</li>
<li>100 centièmes = 1 unité.</li>
</ul>
<div class="g-tip"><strong>Avec l'argent :</strong> 1 € = 100 centimes. Une pièce de 1 centime, c'est 0,01 € (un centième d'euro) ; une pièce de 10 centimes, c'est 0,10 €, soit un dixième d'euro. Donc 2,45 €, c'est 2 euros et 45 centimes.</div>
<div class="g-warn"><strong>Ne confonds pas :</strong> une <strong>dizaine</strong>, c'est 10 unités (à gauche de la virgule). Un <strong>dixième</strong>, c'est une unité partagée en 10 (à droite de la virgule). Même chose pour <strong>centaine</strong> (100 unités) et <strong>centième</strong>.</div>

<h2>À quoi sert la virgule ?</h2>
<p>La virgule est une façon rapide d'écrire des unités et des morceaux d'unité. Elle se place <strong>juste après le chiffre des unités</strong>. Ainsi, 35,78 veut dire : 35 + 7/10 + 8/100.</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Dizaines</th><th>Unités</th><th>,</th><th>Dixièmes</th><th>Centièmes</th></tr></thead>
<tbody><tr><td>3</td><td>5</td><td>,</td><td>7</td><td>8</td></tr></tbody></table></div>
<p>Chaque chiffre a une valeur qui dépend de sa place : dans 35,78, le 7 vaut 7 dixièmes et le 8 vaut 8 centièmes.</p>

<h2>Comment lire un nombre décimal ?</h2>
<p>Dans la vie de tous les jours, on dit souvent « deux virgule quarante-cinq ». Pour bien comprendre, entraîne-toi aussi à le dire avec les unités :</p>
<ul>
<li>2,45 : « 2 unités et 45 centièmes », ou « 2 unités, 4 dixièmes et 5 centièmes » ;</li>
<li>0,8 : « 8 dixièmes » ;</li>
<li>4,36 : « 4 unités et 36 centièmes », c'est aussi 436 centièmes.</li>
</ul>
<p>Dire les nombres de cette façon t'aide pour la suite, surtout pour les comparer.</p>

<h2>Comment comparer 2,5 et 2,45 ?</h2>
<p>On compare <strong>rang par rang</strong>, en partant de la gauche :</p>
<ol class="g-steps">
<li><strong>Les unités :</strong> 2 et 2, c'est pareil. On continue.</li>
<li><strong>Les dixièmes :</strong> 2,5 a <strong>5</strong> dixièmes, 2,45 n'en a que <strong>4</strong>. 5 dixièmes, c'est plus que 4 dixièmes.</li>
<li><strong>Conclusion :</strong> <strong>2,5 &gt; 2,45</strong>. Pas besoin de regarder les centièmes.</li>
</ol>
<p>Tu peux aussi le vérifier avec l'argent : 2,50 € (2 euros et 50 centimes), c'est plus que 2,45 € (2 euros et 45 centimes). Et 5 dixièmes, c'est la même chose que 50 centièmes : 50 centièmes, c'est plus que 45 centièmes.</p>
<div class="g-warn"><strong>Piège n° 1 : comparer les chiffres après la virgule comme des nombres entiers.</strong> Dans 5,3 et 5,05, on peut être tenté de se dire « 3 est plus petit que 5 ». Faux ! 5,3, c'est 5 unités et <strong>3 dixièmes</strong> ; 5,05, c'est 5 unités, <strong>0 dixième</strong> et 5 centièmes. Donc <strong>5,3 &gt; 5,05</strong>.</div>
<div class="g-warn"><strong>Piège n° 2 : croire que le nombre le plus long est le plus grand.</strong> C'est vrai pour les nombres entiers, mais pas pour les décimaux. 1,9 a plus de chiffres que 2, et pourtant <strong>1,9 &lt; 2</strong> : 1,9, c'est même moins que 2 unités.</div>

<h3>Ranger des nombres décimaux</h3>
<p><strong>Exemple :</strong> range dans l'ordre croissant 3,7 ; 3,54 ; 3,07 ; 3,5.</p>
<p>Ils ont tous 3 unités. On regarde les dixièmes : 0 (dans 3,07), puis 5 (dans 3,5 et 3,54), puis 7 (dans 3,7). Entre 3,5 et 3,54, on regarde les centièmes : 0 et 4. Résultat : <strong>3,07 &lt; 3,5 &lt; 3,54 &lt; 3,7</strong>.</p>

<h2>Le zéro change-t-il la valeur d'un nombre ?</h2>
<ul>
<li><strong>Un zéro à la fin</strong>, après la virgule, ne change rien : 2,5 = 2,50, car 5 dixièmes = 50 centièmes. Sur une étiquette, 2,50 € et 2,5 €, c'est le même prix.</li>
<li><strong>Un zéro juste après la virgule</strong> change tout : 2,05 (2 unités et 5 centièmes) n'est pas égal à 2,5 (2 unités et 5 dixièmes).</li>
</ul>

<h2>Placer un nombre décimal sur une droite graduée</h2>
<p>Entre 2 et 3, si on trace 10 petits intervalles égaux, chaque graduation avance d'<strong>un dixième</strong> : 2,1 ; 2,2 ; 2,3… jusqu'à 3. Le nombre 2,45 se trouve entre 2,4 et 2,5, <strong>exactement au milieu</strong>.</p>
<p>La droite graduée aide aussi à comparer : 16,18 est tout près de 16, alors que 16,8 est plus près de 17. Donc <strong>16,8 &gt; 16,18</strong>.</p>

<h2>Calculer avec des nombres décimaux</h2>
<h3>Additionner et soustraire</h3>
<p>On pose l'opération en <strong>alignant les virgules</strong>, pour que les unités soient sous les unités, les dixièmes sous les dixièmes, etc. Si besoin, on complète avec des zéros à la fin.</p>
<ul>
<li>2,5 + 1,25 : on écrit 2,50 + 1,25 = <strong>3,75</strong>.</li>
<li>12,6 − 4,25 : on écrit 12,60 − 4,25 = <strong>8,35</strong>.</li>
</ul>
<h3>Multiplier ou diviser par 10</h3>
<p>Quand on multiplie par 10, chaque chiffre prend une valeur <strong>10 fois plus grande</strong> : les dixièmes deviennent des unités, les centièmes des dixièmes. Ainsi, 3,45 × 10 = <strong>34,5</strong>. Et dans l'autre sens, 34,5 ÷ 10 = <strong>3,45</strong>.</p>
<div class="g-tip"><strong>Vérifie toujours avec un ordre de grandeur :</strong> 3,45 × 10, c'est à peu près 3 × 10 = 30. Un résultat comme 3,450 ou 345 est donc faux.</div>

<h2>En quelle classe apprend-on les nombres décimaux ?</h2>
<p>Tu as d'abord rencontré des nombres à virgule avec l'argent, avant le CM1. Ensuite, d'après le programme officiel de mathématiques du cycle 3 :</p>
<ul>
<li><strong>au CM1</strong>, on étudie les dixièmes et les centièmes, d'abord avec des fractions (comme 7/10), puis avec la virgule ;</li>
<li><strong>au CM2</strong>, on va jusqu'aux <strong>millièmes</strong> ;</li>
<li><strong>en 6e</strong>, on consolide tout cela, on écrit aussi des nombres sous forme de pourcentage et on apprend à multiplier deux nombres décimaux.</li>
</ul>
{quote("Au CM1, les nombres décimaux rencontrés ne vont pas au-delà des centièmes et s'écrivent donc avec au plus deux chiffres après la virgule.", "Programme de mathématiques pour le cycle 3, Bulletin officiel n° 16 du 17 avril 2025")}
<p>Si les fractions te posent encore problème, commence par notre explication <a href="je-ne-comprends-pas-les-fractions.html">Je ne comprends pas les fractions</a> : les dixièmes et les centièmes sont des fractions particulières.</p>

<h2>Je m'entraîne</h2>
<p>Choisis ta classe. Relis la leçon si tu as un doute, puis fais les exercices : la correction est immédiate.</p>
<div class="g-cta">
<a href="decimaux-ce2.html">Nombres décimaux CE2<small>Premiers pas</small></a>
<a href="decimaux-cm1.html">Nombres décimaux CM1<small>Dixièmes, centièmes, comparer</small></a>
<a href="decimaux-cm2.html">Nombres décimaux CM2<small>Millièmes, ranger, calculer</small></a>
<a href="nombres-6e.html">Nombres et calculs 6e<small>Exercices corrigés</small></a>
</div>
<p>Leçons : <a href="cours-decimaux-cm1.html">cours CM1</a> · <a href="cours-decimaux-cm2.html">cours CM2</a> · <a href="cours-nombres-6e.html">cours 6e</a>. Sur papier : la <a href="ressources.html">fiche nombres décimaux CM2 avec corrigé</a>.</p>
""",
    faq=[
        ("Comment savoir quel nombre décimal est le plus grand ?", "Compare rang par rang en partant de la gauche : d'abord les unités, puis les dixièmes, puis les centièmes. Dès qu'un chiffre est plus grand au même rang, le nombre est plus grand. Par exemple, 2,5 > 2,45 car 5 dixièmes est plus grand que 4 dixièmes."),
        ("Est-ce que 2,5 et 2,50 sont égaux ?", "Oui. 5 dixièmes, c'est la même chose que 50 centièmes. Un zéro ajouté à la fin, après la virgule, ne change pas la valeur. Mais 2,05 n'est pas égal à 2,5."),
        ("Quelle est la différence entre une dizaine et un dixième ?", "Une dizaine, c'est 10 unités. Un dixième, c'est une unité partagée en 10 parts égales, donc 0,1. Il faut 100 dixièmes pour faire une dizaine."),
        ("Comment multiplier un nombre décimal par 10 ?", "Chaque chiffre prend une valeur 10 fois plus grande : les dixièmes deviennent des unités. Par exemple, 3,45 × 10 = 34,5. Vérifie avec un ordre de grandeur : environ 3 × 10 = 30."),
    ],
    cta=[('decimaux-cm1.html', 'Exercices décimaux CM1', 'Corrigés tout de suite'),
         ('ressources.html', 'Fiche nombres décimaux à imprimer', 'Avec corrigé'),
         ('je-ne-comprends-pas-les-fractions.html', 'Comprendre les fractions', "L'explication simple")],
    sources=['prog_c3', 'bordeaux_c3', 'eval_cm2_dec'],
))

ARTICLES.append(dict(
    slug='aire-et-perimetre', hub='aide', icon='📏',
    kicker='Aide élèves · Maths',
    title="Je confonds l'aire et le périmètre : comment ne plus me tromper",
    seo_title="Aire et périmètre : la différence expliquée (CM1-6e)",
    description="Aire et périmètre : la différence expliquée simplement, les formules du carré et du rectangle, les unités (cm, cm²), les pièges et des exercices corrigés.",
    intro="Le périmètre et l'aire parlent de la même figure, mais ils ne mesurent pas du tout la même chose. Une fois que tu as compris laquelle « fait le tour » et laquelle « remplit l'intérieur », tu ne les confondras plus.",
    minutes=6,
    updated='2026-12-16', updated_fr='16 décembre 2026',
    tldr=[
        "Le <strong>périmètre</strong>, c'est la <strong>longueur du tour</strong> de la figure. Il s'exprime en cm, en m… comme une longueur.",
        "L'<strong>aire</strong>, c'est la <strong>place à l'intérieur</strong> de la figure. Elle s'exprime en <strong>cm², dm², m²</strong>.",
        "Rectangle : périmètre = <strong>2 × (longueur + largeur)</strong> ; aire = <strong>longueur × largeur</strong>. Carré : périmètre = <strong>4 × côté</strong> ; aire = <strong>côté × côté</strong>.",
        "Piège : deux figures de <strong>même périmètre</strong> n'ont <strong>pas forcément la même aire</strong> (et inversement).",
        "Astuce : une clôture, un ruban, une bordure → <strong>périmètre</strong>. De la peinture, du gazon, du carrelage → <strong>aire</strong>.",
    ],
    body=f"""
<h2>Quelle est la différence entre l'aire et le périmètre ?</h2>
<p>Imagine un jardin rectangulaire.</p>
<ul>
<li>Pour poser une <strong>clôture tout autour</strong>, tu as besoin de connaître la longueur du tour : c'est le <strong>périmètre</strong>.</li>
<li>Pour semer du <strong>gazon sur tout le jardin</strong>, tu as besoin de savoir quelle place il occupe : c'est l'<strong>aire</strong>.</li>
</ul>
{quote("Il sait que le périmètre d'une figure plane est la longueur de son contour.", "Programme de mathématiques pour le cycle 3 (6e), Bulletin officiel n° 16 du 17 avril 2025")}
<div class="g-tip"><strong>Pour t'en souvenir :</strong> le périmètre, c'est le chemin que fait une fourmi qui marche <strong>sur le bord</strong> de la figure. L'aire, c'est ce que tu <strong>recouvres</strong> quand tu colories tout l'intérieur.</div>

<h2>Comment calculer le périmètre ?</h2>
<p>On <strong>additionne les longueurs de tous les côtés</strong>. C'est tout ! Pour un rectangle de 6 cm de long et 4 cm de large :</p>
<p>6 + 4 + 6 + 4 = <strong>20 cm</strong>.</p>
<p>Comme les côtés opposés d'un rectangle sont égaux, on peut aller plus vite :</p>
<ul>
<li><strong>rectangle</strong> : périmètre = 2 × (longueur + largeur) = 2 × (6 + 4) = 20 cm ;</li>
<li><strong>carré</strong> : les 4 côtés sont égaux, donc périmètre = 4 × côté. Un carré de 5 cm de côté a un périmètre de 4 × 5 = <strong>20 cm</strong>.</li>
</ul>
<p>Le périmètre est une <strong>longueur</strong> : il s'exprime en mm, cm, m ou km.</p>

<h2>Comment calculer l'aire ?</h2>
<p>On compte <strong>combien de petits carrés</strong> d'une unité on peut ranger à l'intérieur de la figure. Un <strong>centimètre carré</strong> (1 cm²), c'est l'aire d'un carré de 1 cm de côté.</p>
<p>Dans le rectangle de 6 cm sur 4 cm, on peut ranger 4 rangées de 6 carreaux de 1 cm de côté : 6 × 4 = <strong>24 cm²</strong>. Voilà pourquoi :</p>
<ul>
<li><strong>rectangle</strong> : aire = longueur × largeur = 6 × 4 = 24 cm² ;</li>
<li><strong>carré</strong> : aire = côté × côté. Le carré de 5 cm de côté a une aire de 5 × 5 = <strong>25 cm²</strong>.</li>
</ul>
<div class="g-warn"><strong>Attention aux unités :</strong> on écrit <strong>24 cm²</strong> (centimètres carrés), pas 24 cm. Si tu écris une aire en cm, ou un périmètre en cm², c'est le signe que tu as confondu les deux.</div>
<p>Pour calculer vite, il faut bien connaître ses <a href="apprendre-les-tables-de-multiplication.html">tables de multiplication</a>.</p>

<h2>Même périmètre = même aire ? Non !</h2>
<p>C'est un piège classique : croire que si le tour est le même, l'intérieur est le même. Regarde ces trois figures, qui ont toutes un périmètre de <strong>20 cm</strong> :</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Figure</th><th>Périmètre</th><th>Aire</th></tr></thead>
<tbody>
<tr><td>Carré de 5 cm de côté</td><td>20 cm</td><td>25 cm²</td></tr>
<tr><td>Rectangle de 6 cm sur 4 cm</td><td>20 cm</td><td>24 cm²</td></tr>
<tr><td>Rectangle de 9 cm sur 1 cm</td><td>20 cm</td><td>9 cm²</td></tr>
</tbody></table></div>
<p>Et dans l'autre sens, des rectangles de <strong>même aire</strong> (12 cm²) peuvent avoir des périmètres très différents :</p>
<ul>
<li>4 cm sur 3 cm : aire 12 cm², périmètre <strong>14 cm</strong> ;</li>
<li>6 cm sur 2 cm : aire 12 cm², périmètre <strong>16 cm</strong> ;</li>
<li>12 cm sur 1 cm : aire 12 cm², périmètre <strong>26 cm</strong>.</li>
</ul>
<p>L'aire et le périmètre sont donc <strong>deux grandeurs indépendantes</strong> : l'une peut augmenter pendant que l'autre diminue. Des référents mathématiques de l'académie de Lyon expliquent que cette confusion est très répandue, et qu'elle vient souvent de l'intuition : on a tendance à penser que si une surface grandit, son tour grandit forcément aussi.</p>

<h2>Et pour une figure en forme de L ?</h2>
<p><strong>Exemple :</strong> une figure en L est formée d'un rectangle de 6 cm sur 2 cm, surmonté à gauche d'un rectangle de 2 cm sur 3 cm.</p>
<ol class="g-steps">
<li><strong>L'aire :</strong> on découpe en deux rectangles et on <strong>additionne leurs aires</strong> : 6 × 2 = 12 cm², puis 2 × 3 = 6 cm². Aire totale : 12 + 6 = <strong>18 cm²</strong>.</li>
<li><strong>Le périmètre :</strong> on fait le tour de la figure, côté par côté : 6 + 2 + 4 + 3 + 2 + 5 = <strong>22 cm</strong>.</li>
</ol>
<div class="g-warn"><strong>Piège :</strong> pour le périmètre, on <strong>n'additionne pas</strong> les périmètres des deux rectangles (16 + 10 = 26 cm). Le côté où ils se touchent est à l'intérieur de la figure : il ne fait pas partie du tour.</div>

<h2>Comment convertir des aires ?</h2>
<p>Les unités d'aire ne fonctionnent pas comme les unités de longueur. 1 dm = 10 cm, mais :</p>
<ul>
<li>1 dm² = 10 cm × 10 cm = <strong>100 cm²</strong> ;</li>
<li>1 m² = 10 dm × 10 dm = <strong>100 dm²</strong>, donc 1 m² = <strong>10 000 cm²</strong>.</li>
</ul>
<p><strong>Exemples :</strong> 3 m² = 300 dm² ; 250 cm² = 2,5 dm². Si les virgules te gênent, relis <a href="je-ne-comprends-pas-les-nombres-decimaux.html">notre explication des nombres décimaux</a>.</p>
<div class="g-warn"><strong>Erreur fréquente :</strong> écrire 1 m² = 100 cm². C'est vrai pour les longueurs (1 m = 100 cm), mais pas pour les aires !</div>

<h2>Dans un problème, comment savoir ce qu'on cherche ?</h2>
<p>Pose-toi la question : <strong>est-ce que je fais le tour, ou est-ce que je remplis ?</strong></p>
<ul>
<li><strong>Périmètre</strong> : une clôture, une haie, un ruban autour d'un cadeau, une frise autour d'une pièce, faire le tour d'un terrain en courant.</li>
<li><strong>Aire</strong> : de la peinture sur un mur, de la moquette, du carrelage, du gazon, la surface d'un appartement.</li>
</ul>
<p><strong>Exemple :</strong> un jardin rectangulaire mesure 25 m de long et 12 m de large. Pour la clôture, il faut 2 × (25 + 12) = <strong>74 m</strong> de grillage. Pour le gazon, il faut en semer sur 25 × 12 = <strong>300 m²</strong>.</p>
<p>Pour lire un énoncé sans te perdre, aide-toi de notre méthode <a href="resoudre-un-probleme-de-maths.html">Résoudre un problème de maths</a>.</p>

<h2>En quelle classe apprend-on l'aire et le périmètre ?</h2>
<p>D'après le programme officiel de mathématiques du cycle 3 :</p>
<ul>
<li><strong>au CM1</strong>, tu apprends ce qu'est le périmètre d'une figure et tu le mesures avec une règle graduée. Tu découvres aussi les aires : on compare des surfaces, puis on mesure des aires avec un quadrillage et le cm². Il n'est pas demandé d'apprendre les formules par cœur ;</li>
<li><strong>au CM2</strong>, tu utilises le cm², le dm² et le m², tu convertis des aires et tu détermines l'aire d'un carré ou d'un rectangle ;</li>
<li><strong>en 6e</strong>, les formules du périmètre du carré, du rectangle et du cercle, et celles de l'aire du carré et du rectangle, s'installent progressivement. Tu calcules aussi des périmètres de figures composées.</li>
</ul>
{quote("Il n'est pas attendu de mémorisation de formules de périmètres ou d'aires de figures planes au CM1, l'enseignement privilégiant l'acquisition de leur sens", "Programme de mathématiques pour le cycle 3, Bulletin officiel n° 16 du 17 avril 2025")}
<p>Au CM1, l'important est donc de bien comprendre ce que mesure chaque grandeur, plutôt que de réciter des formules.</p>

<h2>Je m'entraîne</h2>
<p>Choisis ta classe. Relis la leçon si tu as un doute, puis fais les exercices : la correction est immédiate.</p>
<div class="g-cta">
<a href="mesures-cm1.html">Mesures CM1<small>Calculer un périmètre</small></a>
<a href="mesures-cm2.html">Mesures CM2<small>Périmètre et aire du rectangle, conversions d'aires</small></a>
<a href="mesures-6e.html">Grandeurs et mesures 6e<small>Aires, périmètres, conversions</small></a>
</div>
<p>Leçons : <a href="cours-mesures-cm2.html">cours mesures CM2</a> · <a href="cours-mesures-6e.html">cours mesures 6e</a>.</p>
""",
    faq=[
        ("Quelle est la différence entre l'aire et le périmètre ?", "Le périmètre est la longueur du tour d'une figure : il s'exprime en cm ou en m. L'aire est la place occupée à l'intérieur de la figure : elle s'exprime en cm² ou en m²."),
        ("Quelle est la formule de l'aire et du périmètre d'un rectangle ?", "Périmètre du rectangle = 2 × (longueur + largeur). Aire du rectangle = longueur × largeur. Par exemple, pour 6 cm sur 4 cm : périmètre = 20 cm et aire = 24 cm²."),
        ("Deux figures qui ont le même périmètre ont-elles la même aire ?", "Non. Un carré de 5 cm de côté et un rectangle de 9 cm sur 1 cm ont tous les deux un périmètre de 20 cm, mais leurs aires sont 25 cm² et 9 cm²."),
        ("Combien de cm² dans 1 m² ?", "1 m² = 100 dm² et 1 dm² = 100 cm², donc 1 m² = 10 000 cm². Attention : 1 m = 100 cm pour les longueurs, mais 1 m² n'est pas égal à 100 cm²."),
    ],
    cta=[('mesures-cm2.html', 'Exercices mesures CM2', 'Périmètre et aire du rectangle'),
         ('mesures-6e.html', 'Exercices grandeurs et mesures 6e', 'Corrigés tout de suite'),
         ('resoudre-un-probleme-de-maths.html', 'Résoudre un problème de maths', 'La méthode pas à pas')],
    sources=['prog_c3', 'lyon_aireper'],
))

# ════════════════════════════════════════════════════════════════════
# VAGUE 2 — PARENTS : MÉTHODE ET RÉVISIONS
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='reviser-un-controle', hub='parents', icon='📅',
    kicker='Méthode · Contrôles',
    title="Comment réviser un contrôle : le plan sur une semaine",
    seo_title="Comment réviser un contrôle : plan sur une semaine",
    description="Réviser la veille ne suffit pas. Le plan sur une semaine pour préparer un contrôle (J-7 à J-1), les techniques qui marchent selon la recherche et le rôle des parents.",
    intro="Réviser tout la veille donne l'impression de travailler beaucoup, pour un résultat décevant. Mieux vaut quatre petites séances bien placées. Voici un plan simple, du primaire à la 3e.",
    minutes=5,
    tldr=[
        "Commencer <strong>une semaine avant</strong>, avec 3 à 4 séances courtes plutôt qu'une longue.",
        "À chaque séance : <strong>se tester</strong> (questions, exercices sans regarder), puis corriger.",
        "Refaire les <strong>exercices faits en classe</strong>, sans regarder la correction.",
        "La veille : une révision légère et une <strong>bonne nuit</strong>.",
    ],
    body=f"""
<h2>Pourquoi réviser la veille ne marche pas bien</h2>
<p>Ce qu'on apprend en une seule fois s'oublie vite. Répartir le travail sur plusieurs jours (la pratique espacée) et se tester plutôt que relire font partie des techniques d'apprentissage les plus efficaces, selon la grande synthèse de John Dunlosky et de ses collègues (2013).</p>
{stat("61 % vs 40 %", "d'un texte retenu une semaine plus tard après 1 lecture et 3 tests, contre 4 relectures.", "Roediger &amp; Karpicke, Psychological Science, 2006")}

<h2>Le plan sur une semaine</h2>
<ol class="g-steps">
<li><strong>J-7 : faire le tri (15 min).</strong> Lister ce qui tombe au contrôle : leçons, exercices, mots à savoir. Repérer ce qui n'est pas compris et poser la question à l'enseignant.</li>
<li><strong>J-5 : comprendre et fabriquer ses questions (20 min).</strong> Relire une fois chaque leçon, puis écrire 5 questions par leçon (avec les réponses au dos).</li>
<li><strong>J-3 : se tester (20 min).</strong> Répondre à ses questions sans regarder. Refaire 2 ou 3 exercices de classe sans la correction. Noter ce qui coince.</li>
<li><strong>J-1 : retester seulement ce qui coince (15 min).</strong> Pas de nouvelle leçon. Préparer ses affaires, et se coucher à l'heure.</li>
</ol>
<div class="g-tip"><strong>En primaire</strong>, prévoyez plutôt 2 ou 3 séances de 10 minutes et faites les questions à l'oral avec votre enfant. Notre <a href="ressources.html">fiche « Apprendre une leçon »</a> contient un tableau pour noter les séances.</div>

<h2>Les techniques qui marchent</h2>
<ul>
<li><strong>Les questions-réponses</strong> : cartes avec la question d'un côté, la réponse de l'autre.</li>
<li><strong>Refaire les exercices</strong> de classe et des exercices du même type (nos <a href="index.html">exercices corrigés</a> par classe et par thème servent à cela).</li>
<li><strong>Expliquer à quelqu'un</strong> : un parent, un frère, une sœur. Si on n'arrive pas à expliquer, c'est qu'il faut revoir.</li>
<li><strong>Mélanger les types d'exercices</strong> en fin de révision, comme au contrôle.</li>
</ul>
<div class="g-warn"><strong>Peu efficace :</strong> relire plusieurs fois, surligner tout le cours, recopier la leçon au propre. Cela donne l'impression de travailler mais aide peu à retenir.</div>

<h2>Le rôle des parents</h2>
<ul>
<li>Aider à <strong>planifier</strong> : noter les 4 séances dans le <a href="ressources.html">planning de la semaine</a>.</li>
<li><strong>Interroger</strong> à partir des questions préparées par l'enfant.</li>
<li>Protéger le <strong>sommeil</strong> de la veille : une nuit courte peut faire perdre une partie du bénéfice des révisions, car le sommeil aide à consolider ce qu'on a appris.</li>
</ul>
""",
    faq=[
        ("Combien de temps à l'avance faut-il réviser un contrôle ?", "Idéalement une semaine avant, en 3 ou 4 séances courtes. Pour un petit contrôle en primaire, 2 ou 3 séances de 10 minutes suffisent."),
        ("Faut-il faire des fiches de révision ?", "Oui, si elles servent à se tester (questions au recto, réponses au verso). Recopier tout le cours prend du temps et aide peu à retenir."),
        ("Mon enfant dit qu'il « sait tout » mais rate ses contrôles, pourquoi ?", "Il a sans doute relu sa leçon : elle lui paraît familière, mais il ne sait pas encore la retrouver seul. Faites-le se tester sans la leçon sous les yeux."),
    ],
    cta=[('comment-apprendre-une-lecon.html', 'Apprendre une leçon', 'La méthode en 4 étapes'),
         ('ressources.html', 'Planning et fiche méthode', 'À imprimer'),
         ('index.html', 'Exercices corrigés', 'Pour se tester')],
    sources=['dunlosky', 'roediger', 'sommeil'],
))

ARTICLES.append(dict(
    slug='reviser-pendant-les-vacances', hub='parents', icon='☀️',
    kicker='Guide parents · Vacances',
    title="Faut-il réviser pendant les vacances ? Le bon dosage",
    seo_title="Réviser pendant les vacances : le bon dosage",
    description="Faut-il faire travailler son enfant pendant les vacances ? Le bon dosage (10 à 15 minutes), des activités qui font apprendre et des fiches gratuites.",
    intro="Les vacances servent d'abord à se reposer. Mais quelques minutes d'entraînement régulier aident à garder ce qu'on a appris et à reprendre sereinement. Tout est dans le dosage.",
    minutes=4,
    tldr=[
        "Les vacances, c'est d'abord du <strong>repos</strong> : la première semaine, on ne fait rien.",
        "Ensuite, <strong>10 à 15 minutes par jour</strong>, quelques jours par semaine, suffisent largement.",
        "Priorité : <strong>lire</strong> tous les jours, et entretenir les <strong>calculs</strong> et les <strong>tables</strong>.",
        "Apprendre peut passer par le jeu, la cuisine, les courses, les voyages.",
    ],
    body="""
<h2>Pourquoi un peu, mais pas trop</h2>
<p>Ce qu'on n'utilise pas pendant longtemps devient plus difficile à retrouver. C'est vrai pour les tables de multiplication comme pour la conjugaison. Quelques rappels espacés dans le temps (la « pratique espacée », reconnue efficace par la recherche) suffisent à garder les connaissances « au chaud ». À l'inverse, transformer les vacances en école du soir fatigue et décourage.</p>

<h2>Le bon dosage</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Vacances</th><th>Repère indicatif</th></tr></thead>
<tbody>
<tr><td>Petites vacances (2 semaines)</td><td>Rien la première semaine ; 2 ou 3 séances de 10 minutes la seconde, pour reprendre le rythme.</td></tr>
<tr><td>Vacances d'été</td><td>Repos complet au début, puis 10 à 15 minutes, 3 à 4 jours par semaine, surtout les 2 dernières semaines.</td></tr>
</tbody></table></div>
<p>Ces repères sont des conseils d'École Facile, pas une règle officielle : adaptez-les à votre enfant.</p>

<h2>Quoi faire en 10 minutes ?</h2>
<ul>
<li><strong>Lire</strong> : un livre, une BD, un magazine, à voix haute pour les plus jeunes.</li>
<li><strong>Calculer</strong> : une série de <a href="calcul-mental-ce1.html">calcul mental</a> ou de tables, une fiche à imprimer.</li>
<li><strong>Réviser les bases</strong> de l'année écoulée : une page d'exercices de la classe qu'il vient de terminer.</li>
<li><strong>Préparer la classe suivante</strong> en douceur, les derniers jours seulement.</li>
</ul>

<h2>Apprendre sans en avoir l'air</h2>
<ul>
<li><strong>Cuisine</strong> : doubler une recette (proportionnalité), peser, mesurer.</li>
<li><strong>Courses et vacances</strong> : rendre la monnaie, calculer une durée de trajet, lire une carte et son échelle.</li>
<li><strong>Jeux de société</strong> : jeux de cartes, de dés, de lettres.</li>
<li><strong>Carnet de vacances</strong> : écrire quelques lignes sur sa journée.</li>
</ul>

<h2>Des ressources gratuites</h2>
<p>Nos <a href="ressources.html">fiches à imprimer</a> (tables, calcul mental, fractions, conjugaison, avec corrigé) et nos <a href="index.html">exercices interactifs</a> courts sont faits pour ce type de séance de 10 minutes. Pour la rentrée en 6e, consultez aussi <a href="entree-en-sixieme.html">notre guide</a>.</p>
""",
    faq=[
        ("Les cahiers de vacances sont-ils utiles ?", "Ils peuvent l'être si l'enfant les fait par petites séances et sans pression. Quelques minutes de lecture et de calcul régulières peuvent tout aussi bien faire l'affaire."),
        ("Faut-il faire travailler son enfant pendant les vacances de Noël ?", "Ce n'est pas nécessaire. Un peu de lecture et, si vous le souhaitez, 2 ou 3 petites séances avant la reprise suffisent."),
        ("Mon enfant a eu des difficultés cette année, faut-il en faire plus ?", "Ciblez les 2 ou 3 notions qui ont posé problème (par exemple les tables ou les fractions), par séances courtes et régulières, plutôt que de tout revoir."),
    ],
    cta=[('ressources.html', 'Fiches à imprimer', 'Avec corrigé'),
         ('exercices-gratuits.html', 'Exercices gratuits', 'Du CP à la 3e'),
         ('entree-en-sixieme.html', "Préparer l'entrée en 6e", 'Guide parents')],
    sources=['dunlosky'],
))

# ════════════════════════════════════════════════════════════════════
# CLUSTER PARENTS — COMPRENDRE L'ÉCOLE
# ════════════════════════════════════════════════════════════════════

ARTICLES.append(dict(
    slug='cned-cours-par-correspondance-primaire', hub='parents', icon='📬',
    kicker="Guide parents · Instruction en famille",
    title="Cours par correspondance en primaire (CP au CM2) : CNED, autorisation et règles",
    seo_title="Cours par correspondance en primaire : CNED et règles",
    description="Cours par correspondance en primaire : autorisation d'instruction en famille, motifs, dates, CNED réglementé ou libre, gratuité, contrôles à prévoir.",
    intro="Vous envisagez des cours par correspondance, par exemple avec le CNED, pour votre enfant du CP au CM2 ? Depuis la rentrée 2022, ce n'est plus un simple choix d'inscription : il faut une autorisation, accordée seulement pour certains motifs. Voici les règles en vigueur, sans jargon.",
    minutes=7,
    updated='2026-11-13', updated_fr='13 novembre 2026',
    tldr=[
        "De 3 à 16 ans, l'instruction est obligatoire. Suivre des cours à la maison à la place de l'école demande une <strong>autorisation d'instruction dans la famille</strong>, donnée par le Dasen de votre département.",
        "Cette autorisation n'est accordée que pour des <strong>motifs précis</strong> : santé ou handicap, sport ou art intensif, itinérance ou éloignement d'une école, situation propre à l'enfant.",
        "La demande se fait en général <strong>entre le 1er mars et le 31 mai</strong> précédant la rentrée, et elle se renouvelle le plus souvent chaque année.",
        "Au CNED, la <strong>classe complète réglementée</strong> est gratuite avec l'autorisation, mais seulement pour les trois premiers motifs ; la classe complète libre est elle aussi soumise aux règles de l'instruction en famille.",
        "Votre enfant va à l'école et a juste besoin d'un complément ? Les cours à la carte libres du CNED sont accessibles sans condition, et il existe aussi des ressources gratuites.",
    ],
    body=f"""
<h2>Peut-on remplacer l'école par des cours par correspondance ?</h2>
<p>Pas librement. Entre 3 et 16 ans, votre enfant est soumis à l'<strong>obligation d'instruction</strong> et doit être inscrit dans un établissement scolaire, public ou privé. Il peut aussi, sous conditions, recevoir cette instruction dans la famille (on parle parfois d'« école à la maison »). Suivre en famille des cours par correspondance, comme ceux du CNED, en fait partie.</p>
<p>Depuis la rentrée 2022 (décret du 15 février 2022), l'instruction dans la famille est <strong>soumise à une autorisation préalable</strong> du Dasen, le directeur académique des services de l'Éducation nationale de votre département de résidence.</p>
<div class="g-warn"><strong>Important :</strong> au CNED, la classe complète <strong>réglementée</strong> comme la classe complète <strong>libre</strong> sont soumises aux règles de l'instruction en famille. Inscrire son enfant en classe complète au CNED ne dispense donc pas de demander l'autorisation.</div>

<h2>Pour quels motifs l'autorisation peut-elle être accordée ?</h2>
<p>Les motifs sont limités. Le CNED les présente ainsi :</p>
<ul>
<li>la <strong>pratique intensive</strong> d'une activité sportive ou artistique ;</li>
<li>l'<strong>état de santé</strong> ou la <strong>situation de handicap</strong> de l'enfant ;</li>
<li>l'<strong>itinérance</strong> de la famille en France ou l'<strong>éloignement géographique</strong> de tout établissement scolaire public ;</li>
<li>l'existence d'une <strong>situation propre à l'enfant</strong> motivant le projet éducatif.</li>
</ul>
<p>Pour ce dernier motif, le dossier est plus exigeant : il faut notamment présenter par écrit le projet éducatif (méthodes, supports, organisation du temps de l'enfant) et fournir une copie du baccalauréat (ou d'un diplôme équivalent) de la personne qui instruira l'enfant.</p>

<h2>Comment et quand faire la demande ?</h2>
<ol class="g-steps">
<li><strong>Remplir le formulaire</strong> « Demande d'autorisation d'instruction dans la famille » et réunir les pièces demandées (justificatifs d'identité et de domicile, et justificatifs propres au motif, par exemple un certificat médical sous pli fermé pour un motif de santé). Dans certaines académies, la demande peut se faire en ligne.</li>
<li><strong>L'envoyer à la direction des services départementaux de l'Éducation nationale (DSDEN)</strong> entre le 1er mars et le 31 mai inclus précédant la rentrée. Pour certains motifs (santé, handicap, éloignement géographique), une demande hors de cette période est possible si le motif est apparu après le 31 mai, en le justifiant.</li>
<li><strong>Attendre la décision</strong> : le Dasen répond dans un délai de 2 mois à partir de la réception du dossier complet. Sans réponse dans ce délai, la demande est acceptée.</li>
<li><strong>En cas de refus</strong>, vous pouvez le contester dans les 15 jours suivant la notification, par un recours administratif préalable obligatoire auprès d'une commission présidée par le recteur d'académie. Si le refus est confirmé, vous pouvez ensuite saisir le juge administratif.</li>
</ol>
{stat("1er mars – 31 mai", "Période habituelle de dépôt de la demande d'autorisation, avant la rentrée. L'autorisation vaut en principe pour une année scolaire (jusqu'à 3 ans pour un motif de santé ou de handicap).", "Service Public, fiche « Instruction dans la famille »")}
<p>Les formulaires, les pièces exactes et les modalités de dépôt sont détaillés sur la fiche officielle <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F23429" rel="noopener">« Instruction dans la famille » de Service Public</a>. En cas de doute, contactez directement votre DSDEN.</p>

<h2>CNED réglementé ou libre : quelle différence ?</h2>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th></th><th>Classe complète réglementée</th><th>Classe complète libre</th></tr></thead>
<tbody>
<tr><td>Condition</td><td>Autorisation d'instruction dans la famille pour l'un des <strong>trois premiers motifs</strong> (sport ou art, santé ou handicap, itinérance ou éloignement)</td><td>Aucune condition côté CNED, mais l'enfant reste soumis aux règles de l'instruction en famille</td></tr>
<tr><td>Coût</td><td><strong>Gratuit</strong> : l'autorisation vaut avis favorable pour une inscription gratuite</td><td>Conditions d'inscription à consulter sur cned.fr</td></tr>
<tr><td>Suivi</td><td>Certificat de scolarité, conseil de classe et avis d'orientation en fin d'année</td><td>Suivi des devoirs, pas de conseil de classe ; relevé de notes sur demande</td></tr>
</tbody></table></div>
<p>Dans les deux formules, les cours suivent les programmes officiels et couvrent tout le programme de la classe. Les inscriptions sont généralement ouvertes entre juin et novembre. Attention : selon le CNED, le choix du statut (réglementé ou libre) est <strong>définitif</strong> une fois l'inscription validée.</p>
<div class="g-tip"><strong>Bon à savoir :</strong> pour l'inscription réglementée, le CNED demande une copie de l'autorisation elle-même, qui mentionne le niveau de classe et l'autorisation de suivre une classe complète réglementée au CNED. Le formulaire de demande ou l'accusé de réception ne sont pas acceptés.</div>

<h2>Quels contrôles pendant l'année ?</h2>
<ul>
<li><strong>Le maire</strong> mène une enquête dès la 1re année, renouvelée tous les 2 ans jusqu'aux 16 ans de l'enfant.</li>
<li><strong>Un inspecteur</strong> contrôle au moins une fois par an, à partir du 3e mois suivant l'autorisation, les connaissances et compétences de l'enfant, notamment à la fin de chaque cycle (le CP, le CE1 et le CE2 forment le cycle 2 ; le CM1, le CM2 et la 6e, le cycle 3). Le contrôle peut avoir lieu sans prévenir.</li>
<li><strong>Le CNED</strong>, pour ses élèves en classe complète réglementée, transmet chaque mois la liste de ses élèves de 3 à 16 ans à la DSDEN et suit l'assiduité (devoirs rendus) et les résultats.</li>
</ul>
<p>Si deux contrôles pédagogiques successifs sont jugés insuffisants, le Dasen peut mettre la famille en demeure de scolariser l'enfant. Instruire son enfant dans la famille <strong>sans autorisation</strong> expose à une amende de 1 500 €.</p>

<h2>Et les aides financières ?</h2>
<p>Pour les allocations familiales, il faut envoyer l'autorisation à la Caf. En revanche, dans le cas général, un enfant instruit dans la famille n'ouvre pas droit à l'allocation de rentrée scolaire, ni plus tard aux bourses de collège et de lycée. Si l'enfant est inscrit au CNED en classe réglementée, ces aides restent possibles, sous conditions.</p>

<h2>Votre enfant va à l'école et a besoin d'un complément ?</h2>
<p>Si vous cherchez plutôt un complément à l'école qu'un remplacement, plusieurs solutions existent sans autorisation d'instruction en famille :</p>
<ul>
<li>le CNED propose des <strong>cours à la carte à inscription libre</strong>, accessibles sans condition de la grande section à la terminale, avec des inscriptions ouvertes toute l'année pour le primaire ;</li>
<li>parlez d'abord à l'<strong>enseignant</strong> : il sait précisément ce qui pose problème et ce qui peut être fait en classe ;</li>
<li>à la maison, des séances courtes et régulières suffisent souvent. Nos <a href="exercices-gratuits.html">exercices gratuits et corrigés</a>, nos <a href="cours.html">leçons courtes</a> et nos <a href="ressources.html">fiches à imprimer</a> suivent le programme du <a href="programme-cp.html">CP</a> au <a href="programme-cm2.html">CM2</a>, sans inscription ni publicité.</li>
</ul>
<p>Pour organiser ce travail du soir sans conflit, lisez aussi <a href="aider-son-enfant-a-faire-ses-devoirs.html">Aider son enfant à faire ses devoirs</a>.</p>
""",
    faq=[
        ("Peut-on inscrire son enfant au CNED en primaire sans autorisation ?", "Pas en classe complète : la classe complète réglementée comme la classe complète libre sont soumises aux règles de l'instruction en famille, qui exigent une autorisation du Dasen. Les cours à la carte à inscription libre, eux, sont accessibles sans condition, par exemple en complément de l'école."),
        ("Le CNED est-il gratuit en primaire ?", "La classe complète réglementée est gratuite lorsque l'enfant a une autorisation d'instruction dans la famille pour un motif de sport ou d'art intensif, de santé ou de handicap, d'itinérance ou d'éloignement. Pour les autres formules, renseignez-vous directement sur cned.fr."),
        ("Jusqu'à quand peut-on demander l'autorisation d'instruction dans la famille ?", "En général entre le 1er mars et le 31 mai inclus précédant la rentrée. Pour certains motifs (santé, handicap, éloignement géographique), une demande plus tardive est possible si le motif est apparu après le 31 mai, en le justifiant."),
        ("Que se passe-t-il si l'administration ne répond pas ?", "Le Dasen doit répondre dans les 2 mois suivant la réception du dossier complet. Sans réponse dans ce délai, la demande est acceptée."),
        ("Y a-t-il des contrôles quand l'enfant suit des cours à la maison ?", "Oui. Le maire mène une enquête dès la première année, puis tous les 2 ans, et un inspecteur contrôle au moins une fois par an les acquis de l'enfant."),
    ],
    cta=[('exercices-gratuits.html', 'Exercices gratuits du CP à la 3e', 'Corrigés, sans inscription'),
         ('ressources.html', 'Fiches à imprimer', 'Avec corrigé'),
         ('aider-son-enfant-a-faire-ses-devoirs.html', 'Aider son enfant à faire ses devoirs', 'Le guide complet')],
    sources=['sp_ief', 'cned_ief', 'cned_mode', 'cned_oblig'],
))

ARTICLES.append(dict(
    slug='classes-et-ages-ecole-primaire-college', hub='parents', icon='🗓️',
    kicker="Guide parents · Comprendre l'école",
    title="Classes, âges et cycles de l'école : CP, CE1, CE2… à quel âge, quel cycle ?",
    seo_title="Classes et âges à l'école : CP, CE1, CE2, cycles",
    description="Classes et âges de la maternelle à la 3e : à quel âge entre-t-on en CP, CE2 ou 6e, que veulent dire CP, CE1 et CM2, quels sont les cycles 1 à 4. Tableau clair.",
    intro="CP, CE1, CM2, cycle 3… Les sigles de l'école ne sont pas toujours clairs. Voici, en un tableau, quelle classe correspond à quel âge et à quel cycle, de la petite section de maternelle à la 3e, avec les règles officielles qui fixent l'entrée à l'école.",
    minutes=5,
    updated='2026-11-25', updated_fr='25 novembre 2026',
    tldr=[
        "Ce qui compte, c'est l'<strong>année de naissance</strong>, pas le mois : un enfant entre au CP à la rentrée de l'année civile où il a <strong>6 ans</strong>.",
        "L'instruction est obligatoire <strong>de 3 à 16 ans</strong> : l'école maternelle commence l'année civile des 3 ans.",
        "CP = <strong>cours préparatoire</strong> ; CE1 et CE2 = <strong>cours élémentaire</strong> 1re et 2e année ; CM1 et CM2 = <strong>cours moyen</strong> 1re et 2e année.",
        "Quatre cycles : <strong>cycle 1</strong> (maternelle), <strong>cycle 2</strong> (CP-CE1-CE2), <strong>cycle 3</strong> (CM1-CM2-6e), <strong>cycle 4</strong> (5e-4e-3e).",
        "Pour la rentrée 2026, un enfant né en <strong>2020</strong> est en CP, un enfant né en <strong>2018</strong> en CE2, un enfant né en <strong>2015</strong> en 6e.",
    ],
    body=f"""
<h2>Quelle classe à quel âge ? Le tableau de la maternelle à la 3e</h2>
<p>Le tableau ci-dessous donne la classe <strong>habituelle</strong> selon l'année de naissance, pour l'année scolaire 2026-2027. La colonne « âge » indique l'âge que l'enfant atteint au cours de l'année civile 2026 : selon son mois de naissance, il peut avoir un an de moins le jour de la rentrée.</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Classe</th><th>Âge atteint dans l'année de la rentrée</th><th>Né en (rentrée 2026)</th><th>Cycle</th></tr></thead>
<tbody>
<tr><td>Petite section (maternelle)</td><td>3 ans</td><td>2023</td><td rowspan="3">Cycle 1</td></tr>
<tr><td>Moyenne section</td><td>4 ans</td><td>2022</td></tr>
<tr><td>Grande section</td><td>5 ans</td><td>2021</td></tr>
<tr><td>CP</td><td>6 ans</td><td>2020</td><td rowspan="3">Cycle 2</td></tr>
<tr><td>CE1</td><td>7 ans</td><td>2019</td></tr>
<tr><td>CE2</td><td>8 ans</td><td>2018</td></tr>
<tr><td>CM1</td><td>9 ans</td><td>2017</td><td rowspan="3">Cycle 3</td></tr>
<tr><td>CM2</td><td>10 ans</td><td>2016</td></tr>
<tr><td>6e (collège)</td><td>11 ans</td><td>2015</td></tr>
<tr><td>5e</td><td>12 ans</td><td>2014</td><td rowspan="3">Cycle 4</td></tr>
<tr><td>4e</td><td>13 ans</td><td>2013</td></tr>
<tr><td>3e</td><td>14 ans</td><td>2012</td></tr>
</tbody></table></div>
<p>Pour l'année scolaire suivante, il suffit d'ajouter un an à chaque année de naissance. Un enfant peut bien sûr être dans une autre classe que celle du tableau, par exemple s'il a sauté ou refait une classe.</p>

<h2>Pourquoi l'année de naissance compte plus que le mois ?</h2>
<p>Parce que la règle officielle se base sur l'<strong>année civile</strong> (du 1er janvier au 31 décembre). Votre enfant doit être inscrit à l'école élémentaire, donc au CP, dès la rentrée scolaire de l'année civile où il atteint l'âge de 6 ans. Il en va de même pour la maternelle, qui est obligatoire à partir de la rentrée de l'année civile de ses 3 ans.</p>
{stat("3 à 16 ans", "C'est la période pendant laquelle l'instruction est obligatoire : l'enfant doit être inscrit dans un établissement scolaire, public ou privé, ou, sous conditions et avec une autorisation, recevoir l'instruction dans la famille.", "Service Public, fiche « Instruction dans la famille »")}
<p>Conséquence : un enfant né en janvier et un enfant né en décembre de la même année sont dans la même classe, avec parfois presque un an d'écart. C'est normal.</p>
<ul>
<li><strong>Avant 3 ans</strong> : un enfant de 2 ans peut être accueilli en maternelle sous certaines conditions et dans la limite des places disponibles. Renseignez-vous auprès de votre mairie.</li>
<li><strong>Entrer au CP plus tôt</strong> : une demande peut être faite pour un enfant de moins de 6 ans, sous conditions. Parlez-en avec l'école.</li>
<li><strong>Rester en maternelle après 6 ans</strong> : ce n'est pas la règle ; c'est seulement possible dans des cas particuliers, par exemple sur avis de la commission compétente.</li>
</ul>

<h2>Que veulent dire CP, CE1, CE2, CM1 et CM2 ?</h2>
<p>Les cinq classes de l'école élémentaire portent des noms abrégés en sigles :</p>
<ul>
<li><strong>CP</strong> : cours préparatoire ;</li>
<li><strong>CE1</strong> : cours élémentaire 1re année ;</li>
<li><strong>CE2</strong> : cours élémentaire 2e année ;</li>
<li><strong>CM1</strong> : cours moyen 1re année ;</li>
<li><strong>CM2</strong> : cours moyen 2e année.</li>
</ul>
<p>En maternelle, on parle de <strong>petite section</strong>, <strong>moyenne section</strong> et <strong>grande section</strong>. Au collège, les classes se comptent à rebours : <strong>6e, 5e, 4e, 3e</strong> (on dit « la sixième », « la cinquième »…). À la fin de la 3e, les élèves passent le <strong>diplôme national du brevet</strong> (DNB), qui ne conditionne pas le passage en classe supérieure.</p>
<p>L'ensemble maternelle + élémentaire s'appelle l'<strong>école primaire</strong>. Quand on parle de « primaire », on pense souvent seulement au CP-CM2, mais officiellement la maternelle en fait partie.</p>

<h2>Qu'est-ce qu'un cycle, et pourquoi le CP est-il en cycle 2 ?</h2>
<p>Depuis un décret de 2013, la scolarité de la maternelle à la fin du collège est organisée en <strong>quatre cycles</strong> de trois ans chacun. Un cycle regroupe des classes qui partagent les mêmes grands objectifs : cette organisation permet de tenir compte de la progressivité des apprentissages et des besoins de chaque élève.</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Cycle</th><th>Nom officiel</th><th>Classes</th></tr></thead>
<tbody>
<tr><td>Cycle 1</td><td>Cycle des apprentissages premiers</td><td>Petite, moyenne et grande section de maternelle</td></tr>
<tr><td>Cycle 2</td><td>Cycle des apprentissages fondamentaux</td><td>CP, CE1, CE2</td></tr>
<tr><td>Cycle 3</td><td>Cycle de consolidation</td><td>CM1, CM2, 6e</td></tr>
<tr><td>Cycle 4</td><td>Cycle des approfondissements</td><td>5e, 4e, 3e</td></tr>
</tbody></table></div>
<p>Le CP est donc la <strong>première année du cycle 2</strong>, le cycle des apprentissages fondamentaux : lire, écrire, compter. La maternelle forme à elle seule le cycle 1, d'où ce décalage qui surprend souvent.</p>
<div class="g-tip"><strong>Bon à savoir :</strong> le cycle 3 est à cheval sur l'école et le collège. La 6e appartient au même cycle que le CM1 et le CM2 : elle consolide ce qui a été vu à l'école. Pour bien préparer ce passage, lisez <a href="entree-en-sixieme.html">Réussir l'entrée en 6e</a>.</div>

<h2>Que doit savoir mon enfant dans sa classe ?</h2>
<p>Chaque classe a son programme officiel. De nouveaux programmes entrent progressivement en vigueur depuis la rentrée 2025 (notamment en français et en mathématiques). Pour savoir ce qui est attendu cette année, consultez notre page programme du niveau de votre enfant : <a href="programme-cp.html">CP</a>, <a href="programme-ce1.html">CE1</a>, <a href="programme-ce2.html">CE2</a>, <a href="programme-cm1.html">CM1</a>, <a href="programme-cm2.html">CM2</a>, <a href="programme-6e.html">6e</a>, <a href="programme-5e.html">5e</a>, <a href="programme-4e.html">4e</a> ou <a href="programme-3e.html">3e</a>. Chacune renvoie vers des <a href="exercices-gratuits.html">exercices gratuits et corrigés</a> et des <a href="cours.html">leçons courtes</a>.</p>
<p>Vous envisagez une scolarité à la maison ou par correspondance ? Les règles sont expliquées dans <a href="cned-cours-par-correspondance-primaire.html">Cours par correspondance en primaire : CNED et règles</a>.</p>
""",
    faq=[
        ("Quel âge a un enfant en CE2 ?", "En général, il atteint 8 ans au cours de l'année civile de la rentrée. Selon son mois de naissance, il a donc 7 ou 8 ans en septembre. Pour l'année 2026-2027, les élèves de CE2 sont en principe nés en 2018."),
        ("Le CP, c'est quel cycle ?", "Le CP est la première année du cycle 2, le cycle des apprentissages fondamentaux, avec le CE1 et le CE2. Le cycle 1 correspond à la maternelle."),
        ("Que signifie CE1 ?", "CE1 signifie cours élémentaire 1re année. C'est la deuxième classe de l'école élémentaire, après le CP et avant le CE2."),
        ("Mon enfant est né en décembre, entrera-t-il au CP un an plus tard ?", "En principe, non. La règle se base sur l'année civile : il entre au CP à la rentrée de l'année où il a 6 ans, même s'il ne les fête qu'en décembre. Il sera simplement parmi les plus jeunes de sa classe."),
        ("La 6e, c'est l'école ou le collège ?", "La 6e est la première année du collège, mais elle appartient au cycle 3, avec le CM1 et le CM2 de l'école élémentaire. Le cycle 4 regroupe ensuite la 5e, la 4e et la 3e."),
    ],
    cta=[('programme-cp.html', 'Le programme de CP', "Ce qu'il faut savoir en fin d'année"),
         ('entree-en-sixieme.html', "Réussir l'entrée en 6e", 'Organisation, Devoirs faits'),
         ('exercices-gratuits.html', 'Exercices gratuits du CP à la 3e', 'Corrigés, sans inscription')],
    sources=['sp_ief', 'sp_inscr_elem', 'sp_inscr_mat', 'sp_primaire', 'eduscol_elem', 'eduscol_cal', 'decret_cycles', 'onisep_dnb'],
))

ARTICLES.append(dict(
    slug='mon-enfant-a-du-mal-a-lire', hub='parents', icon='📖',
    kicker="Guide parents · Lecture",
    title="Mon enfant a du mal à lire en CP ou en CE1 : ce qui est normal, quand en parler, à qui",
    seo_title="Mon enfant a du mal à lire (CP, CE1) : que faire ?",
    description="Mon enfant a du mal à lire en CP ou CE1 : les attendus officiels, ce qui est fréquent, quand en parler à l'enseignant, le rôle du Rased et du médecin.",
    intro="Votre enfant lit lentement, bute sur les mots ou n'aime pas lire ? Apprendre à lire prend du temps, et tous les enfants n'avancent pas au même rythme. Voici ce que le programme attend en CP et en CE1, ce que fait l'école pour repérer les difficultés, et à qui vous adresser si vous vous inquiétez.",
    minutes=6,
    updated='2026-12-23', updated_fr='23 décembre 2026',
    tldr=[
        "Apprendre à lire s'étale sur <strong>tout le cycle 2</strong> (CP, CE1, CE2) : une lecture encore lente en CP ou en début de CE1 est fréquente.",
        "Le programme fixe des objectifs de fin d'année : en fin de CP, au moins <strong>30 mots par minute</strong> sans préparation (50 après préparation) ; en fin de CE1, <strong>70 mots par minute</strong>.",
        "L'école repère les élèves fragiles grâce aux <strong>évaluations nationales</strong> de début d'année et doit alors leur proposer une aide adaptée.",
        "Votre premier interlocuteur est <strong>l'enseignant</strong>. Il peut faire appel au <strong>Rased</strong>, avec votre accord.",
        "La vue, l'audition et le langage sont vérifiés lors de la <strong>visite médicale de la 6e année</strong> et des examens de santé obligatoires. En cas de doute, parlez-en au médecin : lui seul peut poser un diagnostic.",
    ],
    body=f"""
<h2>Est-ce normal que mon enfant lise encore lentement ?</h2>
<p>Souvent, oui. Apprendre à lire est l'objectif central du cycle 2, qui va du CP au CE2. Au CP, l'enfant apprend à associer les lettres et les sons et à les assembler en syllabes, puis en mots. Ensuite, il doit <strong>automatiser</strong> ce décodage pour lire plus vite et pouvoir se concentrer sur le sens. Cela demande des mois d'entraînement, et les enfants n'avancent pas tous au même rythme.</p>
{stat("1 sur 3", "En septembre 2025, en début de CE1, 67,5 % des élèves avaient une maîtrise satisfaisante de la fluence de lecture. Les autres étaient dans le groupe « fragile » (24,2 %) ou « à besoins » (8,3 %), qui ont besoin d'un accompagnement dès le début de l'année.", "DEPP, Note d'information n° 26.31, juillet 2026")}
<p>Autrement dit, beaucoup d'enfants ont encore besoin de consolider leur lecture en entrant au CE1. Ce n'est ni rare ni le signe d'un échec : c'est précisément le moment où l'école renforce l'entraînement.</p>

<h2>Que doit savoir lire un enfant en fin de CP et de CE1 ?</h2>
<p>Le programme de français du cycle 2, en vigueur depuis la rentrée 2025, fixe des objectifs de vitesse de lecture à voix haute, sur un texte adapté au niveau de l'enfant :</p>
<div class="g-table-wrap"><table class="g-table">
<thead><tr><th>Classe</th><th>Objectif du programme (lecture à voix haute)</th></tr></thead>
<tbody>
<tr><td>Milieu du CP</td><td>Déchiffrer entre 15 et 30 mots par minute</td></tr>
<tr><td>Fin du CP</td><td>Au moins 30 mots par minute sans préparation, 50 après préparation ; déchiffrer tous les mots</td></tr>
<tr><td>Fin du CE1</td><td>70 mots par minute, en respectant la ponctuation</td></tr>
<tr><td>Fin du CE2</td><td>90 mots par minute, avec une lecture expressive</td></tr>
</tbody></table></div>
<p>Ce sont des <strong>objectifs de fin d'année pour la classe</strong>, pas un examen à faire passer à la maison avec un chronomètre. La vitesse n'est d'ailleurs qu'une partie de la lecture : le programme rappelle que la <strong>compréhension</strong> est la finalité de l'apprentissage. Pour voir tout ce qui est attendu cette année, consultez le <a href="programme-cp.html">programme du CP</a> ou celui du <a href="programme-ce1.html">CE1</a>.</p>

<h2>Comment l'école repère-t-elle les difficultés de lecture ?</h2>
<p>Les élèves passent des <strong>évaluations nationales</strong> en début de CP et de CE1. À partir du CE1, elles comprennent un exercice de <strong>fluence</strong> : l'enseignant fait lire à l'enfant, seul, un texte à voix haute pendant une minute et compte les mots lus correctement. Cet exercice mesure l'automatisation du décodage ; il n'évalue ni la compréhension ni l'expressivité.</p>
<p>Le programme demande à l'enseignant de s'appuyer sur ces évaluations pour identifier les élèves dont les acquis sont fragiles, et de mettre <strong>immédiatement</strong> en place pour eux une pédagogie différenciée. Il mesure aussi régulièrement la vitesse de lecture pour former des groupes d'entraînement.</p>
<p>Si l'aide en classe ne suffit pas, l'équipe peut proposer d'autres dispositifs, comme un <strong>programme personnalisé de réussite éducative</strong> (PPRE). À l'école primaire, depuis le décret du 16 mars 2024, la participation de l'élève au dispositif d'aide mis en place par l'équipe pédagogique est obligatoire. Toutes les aides gratuites de l'école sont détaillées dans notre guide <a href="soutien-scolaire-gratuit.html">Soutien scolaire gratuit</a>.</p>

<h2>Quand faut-il en parler, et à qui ?</h2>
<p>Inutile d'attendre la fin de l'année : dès que vous vous posez des questions, parlez-en. Trois interlocuteurs peuvent vous aider :</p>
<ol class="g-steps">
<li><strong>L'enseignant</strong>, en premier. Demandez un rendez-vous et apportez vos observations : ce qui coince (les sons, les mots longs, la compréhension), depuis quand, comment se passe la lecture du soir. Il vous dira ce qu'il observe en classe et ce qui est mis en place.</li>
<li><strong>Le Rased</strong> (réseau d'aides spécialisées aux élèves en difficulté). Il réunit des professeurs des écoles spécialisés et un psychologue de l'Éducation nationale, pour les élèves de la maternelle et de l'élémentaire. Il intervient à la demande de l'équipe pédagogique, et les parents doivent donner leur accord avant toute intervention. Si besoin, il peut vous conseiller de vous adresser à des services extérieurs à l'école.</li>
<li><strong>Le médecin</strong> (médecin traitant ou pédiatre). Une difficulté de lecture peut avoir des causes variées ; seul un professionnel de santé peut dire s'il y a un problème de santé et, si nécessaire, vous orienter vers un spécialiste.</li>
</ol>
<div class="g-warn"><strong>Pas de diagnostic sur Internet :</strong> une lecture lente ne suffit pas à conclure à un trouble. Évitez les tests en ligne et les conclusions hâtives ; appuyez-vous sur l'enseignant et sur le médecin.</div>

<h2>La vue, l'audition et le langage sont-ils vérifiés ?</h2>
<p>Oui, à plusieurs moments. Pendant la scolarité en primaire, une <strong>visite médicale</strong> est prévue au cours de la 6e année de l'enfant, en grande section ou au CP. Elle est gratuite et la présence d'un parent est fortement conseillée. Son objectif principal est de repérer les signes qui peuvent entraîner des difficultés d'apprentissage : <strong>problèmes visuels, auditifs ou troubles du langage</strong>.</p>
{stat("6 ans, 8-9 ans…", "Des examens de santé obligatoires sont aussi prévus chez le médecin généraliste ou le pédiatre, notamment à 6 ans puis entre 8 et 9 ans. Ils comprennent un dépistage des troubles de la vue, de l'audition et du langage, et sont remboursés à 100 %, hors dépassements d'honoraires.", "Service Public, fiche « Visites médicales de l'enfant : examens obligatoires »")}
<p>Si vous avez un doute sur la vue ou l'audition de votre enfant, n'attendez pas ces rendez-vous : parlez-en à son médecin.</p>

<h2>Comment l'aider à la maison sans pression ?</h2>
<ul>
<li><strong>Quelques minutes chaque jour</strong> : de courtes séances régulières sont plus faciles à tenir qu'une longue séance. En classe aussi, le programme prévoit de lire tous les jours.</li>
<li><strong>Lisez avec lui les textes de la classe</strong> : au CP, l'enseignant donne des textes que l'enfant peut déchiffrer avec les sons déjà appris : c'est sur ces textes qu'il peut réussir et prendre confiance.</li>
<li><strong>Faites-le lire à voix haute</strong>, puis posez une ou deux questions sur l'histoire : « Qui ? Où ? Que se passe-t-il ensuite ? »</li>
<li><strong>Continuez à lui lire des histoires</strong> plus longues qu'il ne pourrait lire seul : cela nourrit son vocabulaire, sa compréhension et son envie de lire.</li>
<li><strong>Valorisez les progrès</strong> plutôt que les erreurs, et arrêtez si la séance tourne aux larmes. Notre article <a href="mon-enfant-n-y-arrive-pas.html">Mon enfant dit « je n'y arrive pas »</a> donne les bons réflexes.</li>
</ul>
<p>Pour varier, de courts exercices corrigés tout de suite aident aussi à consolider : voyez nos <a href="orthographe-cp.html">exercices d'orthographe de CP</a>, de <a href="vocabulaire-cp.html">vocabulaire</a> et nos <a href="ressources.html">fiches gratuites à imprimer</a>.</p>
""",
    faq=[
        ("Mon enfant lit lentement en CE1, est-ce grave ?", "Pas forcément. En septembre 2025, environ un élève sur trois avait encore, en début de CE1, une fluence de lecture jugée « fragile » ou « à besoins ». L'objectif du programme est d'atteindre 70 mots par minute en fin de CE1. Parlez-en à l'enseignant : il sait où en est votre enfant et ce qui est prévu pour l'aider."),
        ("Combien de mots par minute doit lire un enfant en fin de CP ?", "Le programme fixe, en fin de CP, au moins 30 mots par minute sur un texte adapté lu sans préparation, et 50 mots par minute après préparation. Ce sont des objectifs de fin d'année, pas un test à faire passer à la maison."),
        ("Qu'est-ce que le Rased ?", "C'est le réseau d'aides spécialisées aux élèves en difficulté, composé de professeurs des écoles spécialisés et d'un psychologue de l'Éducation nationale. Il intervient à la demande de l'équipe pédagogique, et les parents doivent donner leur accord avant toute intervention."),
        ("Faut-il consulter un médecin si mon enfant a du mal à lire ?", "Commencez par en parler à l'enseignant. Si vous avez un doute sur la santé de votre enfant (vue, audition, langage), parlez-en à son médecin traitant ou à son pédiatre : seul un professionnel de santé peut poser un diagnostic et, si besoin, orienter vers un spécialiste."),
    ],
    cta=[('soutien-scolaire-gratuit.html', 'Soutien scolaire gratuit', "Les aides proposées par l'école"),
         ('programme-cp.html', 'Le programme de CP', 'Leçons et exercices'),
         ('mon-enfant-n-y-arrive-pas.html', "Mon enfant dit « je n'y arrive pas »", 'Les bons réflexes')],
    sources=['prog_c2_fr', 'eduscol_cal', 'depp_fluence', 'onisep_rased', 'ih2ef_accomp', 'sp_sante_prim', 'sp_examens'],
))

# ── Pages hub ─────────────────────────────────────────────────────────
HUBS = {
    'parents': dict(
        slug='parents', icon='👪', kicker='Espace parents',
        title="Espace parents : accompagner son enfant du CP à la 3e",
        seo_title="Espace parents : devoirs, méthode, motivation",
        description="Guides gratuits pour les parents : devoirs, motivation, organisation, blocages, entrée en 6e. Sources officielles et fiches à imprimer.",
        intro="Des guides courts et sourcés pour accompagner votre enfant sans stress : devoirs, méthode, motivation, programme. Et des outils gratuits à imprimer.",
    ),
    'aide': dict(
        slug='aide', icon='🆘', kicker='Aide élèves',
        title="Je n'y arrive pas ! L'aide aux élèves, du CP à la 3e",
        seo_title="Je n'y arrive pas : l'aide aux élèves (CP à 3e)",
        description="Fractions, tables, divisions, Pythagore, homophones, participe passé : tu bloques ? Explications simples, erreurs à éviter, exercices corrigés.",
        intro="Tu bloques sur une notion ? Choisis-la : on t'explique simplement, on te montre les erreurs à éviter, puis tu t'entraînes avec des exercices corrigés.",
    ),
}
