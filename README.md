# ICIK Robot Connectors

![Concept illustration — not a real product or certification](assets/connectors-hero.png)

**Community robotics connectors / Connecteurs robotiques communautaires**

[English](#english) · [Français](#français)

## English

An Icikonshop Robotics initiative supporting future interoperability.

### Planned scope

Authorized manufacturer adapters, capability discovery, permissions, simulation and community review. Hardware safety remains independent of AI and connectors.

### Participation and status

Propose requirements through [GitHub Issues](https://github.com/Icikonshop/icik-robot-connectors/issues). Use synthetic data; do not disclose credentials, personal information or proprietary third-party code. Physical integration requires explicit authorization and independent safety controls.

Early-stage public presentation. No operational connector or confirmed manufacturer partnership. Licensing remains under review; no open-source license is granted.

## Français

Une initiative d'Icikonshop Robotics pour la future interopérabilité.

### Périmètre envisagé

Adaptateurs fabricants autorisés, découverte des capacités, permissions, simulation et revue communautaire. La sécurité matérielle reste indépendante de l'IA et des connecteurs.

### Participation et statut

Proposez vos besoins via les [Issues GitHub](https://github.com/Icikonshop/icik-robot-connectors/issues). Utilisez des données fictives ; ne divulguez ni identifiants, ni données personnelles, ni code propriétaire tiers. L'intégration physique exige une autorisation explicite et des contrôles de sécurité indépendants.

Présentation publique en phase initiale. Aucun connecteur opérationnel ni partenariat fabricant confirmé. Les licences restent en étude ; aucune licence open source n'est accordée.

## Prototype / Brouillon v0.1.0

Draft v0.1.0 adds a read-only in-process fictional connector, metadata schema, explicit capability grants and default refusal. The fixture records only local synthetic tests; this is not manufacturer evidence, authorization or physical compatibility.

Le brouillon v0.1.0 ajoute un connecteur fictif en lecture seule, un schéma de métadonnées, des capacités explicitement accordées et un refus par défaut. La fiche consigne uniquement des tests fictifs locaux ; ni approbation fabricant, ni autorisation ni compatibilité physique.

Use an isolated Python environment / Utiliser un environnement Python isolé :

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

[Local licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Related projects / Projets associés

- [icik-robot-brain-sdk](https://github.com/Icikonshop/icik-robot-brain-sdk)
- [icik-robot-brain-api](https://github.com/Icikonshop/icik-robot-brain-api)
- [icik-robot-brain-package](https://github.com/Icikonshop/icik-robot-brain-package)
- [icik-robot-connectors-registry](https://github.com/Icikonshop/icik-robot-connectors-registry)
- [ICIK Robotics Community](https://github.com/Icikonshop/icik-robotics-community)

## Community documents / Documents communautaires

- [CONTRIBUTING](https://github.com/Icikonshop/icik-robotics-community/blob/main/CONTRIBUTING.md)
- [CODE_OF_CONDUCT](https://github.com/Icikonshop/icik-robotics-community/blob/main/CODE_OF_CONDUCT.md)
- [SECURITY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SECURITY.md)
- [GOVERNANCE](https://github.com/Icikonshop/icik-robotics-community/blob/main/GOVERNANCE.md)
- [LICENSING](https://github.com/Icikonshop/icik-robotics-community/blob/main/LICENSING.md)
- [ROADMAP](https://github.com/Icikonshop/icik-robotics-community/blob/main/ROADMAP.md)
- [SAFETY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SAFETY.md)
- [PARTNERSHIPS](https://github.com/Icikonshop/icik-robotics-community/blob/main/PARTNERSHIPS.md)

© 2026–2027 Icikonshop SASU. See / Voir [LICENSING.md](LICENSING.md).
