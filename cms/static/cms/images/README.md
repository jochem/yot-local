# YOT Images Directory

Plaats hier de afbeeldingen van yot.nl die gebruikt worden in de templates.

## Gebruik in templates

```django
{% load static %}

<img src="{% static 'cms/images/logo.png' %}" alt="YOT Logo">
```

## Direct van yot.nl refereren

Je kunt ook direct naar afbeeldingen op yot.nl refereren:

```django
<img src="https://yot.nl/path/to/image.jpg" alt="Description">
```

## Welke afbeeldingen?

Voeg hier de specifieke afbeeldingen toe die je wilt gebruiken:
- Logo
- Hero afbeeldingen
- Feature icons
- Andere assets

