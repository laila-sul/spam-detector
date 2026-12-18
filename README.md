# 📩 Détecteur de SMS Spam — Projet ML de bout en bout

Du chargement des données jusqu'au déploiement en ligne avec Streamlit.

## Structure du projet

```
spam-detector/
├── data/sms.tsv        # dataset déjà nettoyé (5 572 SMS)
├── train.py            # entraîne et compare 3 modèles, sauvegarde le meilleur
├── model.joblib        # le modèle sauvegardé (créé par train.py)
├── app.py              # l'application web Streamlit
├── requirements.txt    # les bibliothèques à installer
└── .gitignore
```

---

## Étape 1 — Installer et entraîner (en local)

```bash
pip install -r requirements.txt
python train.py
```

Résultat obtenu :

| Modèle              | Accuracy | Precision | Recall | F1-score |
|---------------------|----------|-----------|--------|----------|
| Naive Bayes         | 0.9605   | 1.0000    | 0.7047 | 0.8268   |
| Logistic Regression | 0.9731   | 1.0000    | 0.7987 | 0.8881   |
| **Linear SVM**      | **0.9848** | 0.9853  | **0.8993** | **0.9404** |

**Pourquoi le F1-score et pas l'accuracy ?** Seulement 13 % des SMS sont des spams.
Un modèle qui répond toujours « normal » aurait déjà 87 % d'accuracy sans rien détecter.
Le Naive Bayes a 96 % d'accuracy mais rate 30 % des spams (recall = 0.70).
Le F1-score combine precision et recall : c'est la bonne métrique pour des classes déséquilibrées.

→ **Meilleur modèle : Linear SVM**, sauvegardé dans `model.joblib`.

## Étape 2 — Lancer l'application en local

```bash
streamlit run app.py
```

Le navigateur s'ouvre sur `http://localhost:8501`.

---

## Étape 3 — Mettre le projet sur GitHub

1. Créer un compte sur [github.com](https://github.com) (si ce n'est pas déjà fait).
2. Cliquer sur **New repository** → nom : `spam-detector` → **Public** → **Create repository**
   (ne pas cocher « Add a README », on en a déjà un).
3. Dans le terminal, à l'intérieur du dossier du projet :

```bash
git init
git add .
git commit -m "Premier commit : détecteur de spam"
git branch -M main
git remote add origin https://github.com/VOTRE_PSEUDO/spam-detector.git
git push -u origin main
```

> **Important :** `model.joblib` doit bien être envoyé sur GitHub, sinon l'application en ligne ne trouvera pas le modèle.

**Alternative sans terminal :** sur la page du repository vide, cliquer sur
**uploading an existing file**, glisser tous les fichiers (et le dossier `data`), puis **Commit changes**.

**Pour les modifications suivantes :**

```bash
git add .
git commit -m "description du changement"
git push
```

---

## Étape 4 — Déployer sur Streamlit Community Cloud (gratuit)

1. Aller sur [share.streamlit.io](https://share.streamlit.io) et se connecter **avec son compte GitHub**.
2. Cliquer sur **Create app** → **Deploy a public app from GitHub**.
3. Remplir :
   - **Repository** : `VOTRE_PSEUDO/spam-detector`
   - **Branch** : `main`
   - **Main file path** : `app.py`
   - **App URL** (optionnel) : choisir un nom, ex. `spam-detector-est`
4. Cliquer sur **Deploy** et attendre 1 à 3 minutes.

L'application est en ligne à une adresse du type :
`https://spam-detector-est.streamlit.app` → **c'est ce lien qu'on partage** 🎉

Chaque `git push` met à jour l'application en ligne automatiquement.

---

## ⚠️ Erreurs fréquentes

| Problème | Solution |
|---|---|
| `ModuleNotFoundError` en ligne | La bibliothèque manque dans `requirements.txt` |
| `FileNotFoundError: model.joblib` | Le fichier n'a pas été poussé sur GitHub |
| Erreur ou avertissement de version au chargement du modèle | La version de scikit-learn dans `requirements.txt` doit être **la même** que celle utilisée pour entraîner. Vérifier avec `pip show scikit-learn` et corriger la ligne `scikit-learn==...` |
