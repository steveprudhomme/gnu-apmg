"""Short bilingual help; machine keys and private exception contents stay unchanged."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import json
import sys

ARGUMENTS = {
    'help': 'Afficher cette aide, puis quitter / Show this help, then exit',
    'version': 'Afficher la version / Show the version',
    'source': 'Dossier ou photo à lire / Directory or photo to read',
    'db': 'Base privée hors des photos et de Git / Private database outside photos and Git',
    'exiftool': "Chemin du lecteur de métadonnées ExifTool / Path to the ExifTool metadata reader",
    'no_exif': "Ignorer la lecture des métadonnées pour cet essai / Skip metadata reading for this trial",
    'jsonl': 'Liste privée des résultats, une ligne par entrée / Private results list, one entry per line',
    'output': 'Nouvelle sortie privée / New private output',
    'observations': "Fichiers de propositions de la Phase 2 / Phase 2 suggestion files",
    'references': 'Fichier des réponses humaines vérifiées / File of checked human answers',
    'prepared': 'Dossier des copies déjà préparées / Directory of already prepared copies',
    'edge': 'Longueur maximale en pixels, de 256 à 4096 / Maximum edge in pixels, from 256 to 4096',
    'model': 'Nom du modèle déjà installé / Name of an already installed model',
    'detection': 'Dossier du modèle qui repère le texte / Directory of the text detection model',
    'recognition': 'Dossier du modèle qui lit le texte / Directory of the text reading model',
    'input': 'Fichier de propositions à lire / Suggestion file to read',
    'session': 'Dossier privé de la revue / Private review directory',
    'decisions': 'Fichier des choix humains exportés / File of exported human choices',
    'actor': 'Nom ou pseudonyme déclaré / Declared name or nickname',
    'images': 'Dossier des copies de photos / Directory of photo copies',
    'export': 'Dossier du lot XMP de référence / Directory of the reference XMP bundle',
    'lab': 'Dossier privé du laboratoire / Private laboratory directory',
    'index': 'Dossier de la recherche locale / Local search directory',
    'text': 'Mots à rechercher ensemble / Words to find together',
    'query': 'Texte à chercher dans le catalogue / Text to find in the catalogue',
    'kind': 'Type : objet, description ou texte lu / Type: object, description or recognized text',
    'limit': 'Nombre maximal de résultats, de 1 à 100 / Maximum results, from 1 to 100',
    'include_retired': 'Inclure les concepts retirés / Include retired concepts',
    'command': 'Action à exécuter / Action to perform',
}
COMMANDS = {
    'scan': 'Inventorier les photos sans les modifier / Inventory photos without changing them',
    'report': 'Afficher les nombres du dernier inventaire / Show inventory counts',
    'prepare': 'Préparer des copies privées / Prepare private copies',
    'vision': 'Proposer une description avec le modèle local / Suggest a description with the local model',
    'ocr': "Lire le texte dans une copie / Read text in a copy",
    'create': 'Créer une revue privée des mots-clés / Create a private keyword review',
    'apply': 'Importer les décisions humaines exportées / Import exported human decisions',
    'render': 'Actualiser la page de revue / Refresh the review page',
    'status': 'Afficher les nombres de la revue / Show review counts',
    'plan': "Prévoir l'export sans créer de copies / Plan export without creating copies",
    'export': 'Créer des copies avec leurs compagnons XMP / Create copies with their XMP sidecars',
    'rollback': "Annuler les changements XMP du lot / Undo the bundle's XMP changes",
    'build': 'Créer un index de recherche privé / Create a private search index',
    'query': 'Rechercher des mots dans les propositions / Find words in suggestions',
    'compare': 'Comparer les fichiers du laboratoire / Compare laboratory files',
}


class BilingualParser(argparse.ArgumentParser):
    """Preserve argparse behavior while providing short paired help for every option."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._positionals.title = 'Paramètres / Parameters'
        self._optionals.title = 'Options'
        self.epilog = 'Aide par symptôme : docs/manual/troubleshooting.md / Help by symptom: docs/manual/troubleshooting.en.md'

    def add_argument(self, *args, **kwargs):
        name = kwargs.get('dest') or next((s for s in args if s.startswith('--')), args[0])
        name = name.lstrip('-').replace('-', '_')
        if name in ARGUMENTS:
            kwargs['help'] = ARGUMENTS[name]
        return super().add_argument(*args, **kwargs)

    def add_subparsers(self, **kwargs):
        kwargs.setdefault('parser_class', type(self))
        action = super().add_subparsers(**kwargs)
        original = action.add_parser

        def add_parser(name, **options):
            if name in COMMANDS:
                options['help'] = COMMANDS[name]
                options.setdefault('description', COMMANDS[name])
            return original(name, **options)

        action.add_parser = add_parser
        return action

    def error(self, message):
        self.print_usage(file=sys.stderr)
        self.exit(2, 'Commande incomplète ou invalide. / Incomplete or invalid command.\n'
            f'Option concernée / Affected option: {message}\n'
            'Consultez --help pour les paramètres. / Read --help for parameters.\n')


def error_messages(error):
    """Return actionable summaries without leaking arbitrary model or metadata text."""
    reason = str(error).casefold()
    if isinstance(error, FileNotFoundError):
        return {'message_fr':'Un fichier manque. Vérifiez le chemin indiqué.',
                'message_en':'A file is missing. Check the supplied path.'}
    if isinstance(error, PermissionError):
        return {'message_fr':"Le dossier est inaccessible. Vérifiez vos droits d'accès.",
                'message_en':'The directory is not accessible. Check your access permissions.'}
    if isinstance(error, ImportError):
        return {'message_fr':"Un outil manque. Suivez le guide d'installation avant de relancer la commande.",
                'message_en':'A tool is missing. Follow the installation guide before running the command again.'}
    if isinstance(error, json.JSONDecodeError):
        return {'message_fr':"Le fichier de données est illisible. Reprenez un export complet.",
                'message_en':'The data file cannot be read. Use a complete export.'}
    if any(word in reason for word in ('already exists','session exists','must be new','existe déjà')):
        return {'message_fr':'La sortie existe déjà. Choisissez un nouveau nom sans supprimer vos résultats.',
                'message_en':'The output already exists. Choose a new name without deleting your results.'}
    if any(word in reason for word in ('do not match','stale','changed','empreinte')):
        return {'message_fr':'Les données ont changé. Reprenez les fichiers de la même session ou créez une nouvelle session.',
                'message_en':'The data changed. Use files from the same session or create a new session.'}
    if any(word in reason for word in ('outside','hors du','dépôt git','private output')):
        return {'message_fr':'La sortie doit rester privée. Choisissez un dossier hors des sources et de Git.',
                'message_en':'The output must stay private. Choose a directory outside sources and Git.'}
    if 'incomplete model response' in reason:
        return {'message_fr':"La réponse du modèle est incomplète. Conservez cet échec et utilisez une nouvelle sortie pour réessayer.",
                'message_en':'The model response is incomplete. Keep this failure and use a new output to retry.'}
    return {'message_fr':"L'opération a été refusée. Vérifiez les fichiers avec le guide de dépannage.",
            'message_en':'The operation was refused. Check the files with the troubleshooting guide.'}


def error_text(error):
    messages = error_messages(error)
    return 'FR : '+messages['message_fr']+'\nEN: '+messages['message_en']+'\n'
