"""Exemple minimal de complétion de chat avec le SDK officiel Mistral.

Prérequis :
  1. Générer une clé API dans Mistral Studio (https://console.mistral.ai) :
     - Se connecter à la console (La Plateforme / Studio), ouvrir la section
       « API Keys » (Clés API).
     - Cliquer sur « Create new key », lui donner un nom, puis copier la clé
       affichée (elle ne sera plus visible ensuite).
  2. Définir la clé dans le terminal :
       export MISTRAL_API_KEY="votre_clé_api"
  3. Installer le SDK officiel :
       pip install mistralai
  4. Exécuter depuis le dossier du projet :
       python main.py
"""

import os
import sys

try:
    from mistralai.client import Mistral  # SDK >= 2.0
except ImportError:
    from mistralai import Mistral  # SDK 1.x


def main() -> None:
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        sys.exit("Erreur : MISTRAL_API_KEY n'est pas défini dans l'environnement.")

    client = Mistral(api_key=api_key)

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[
            {"role": "system", "content": "Tu es un assistant concis qui répond en français."},
            {"role": "user", "content": "Résume en une phrase ce qu'est la communication non verbale."},
        ],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
