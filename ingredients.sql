DROP TABLE IF EXISTS recettes;
CREATE TABLE recettes
(
    plat text,
    ingredient text,
    quantite integer,
    unite text
);

DROP TABLE IF EXISTS garde_manger;
CREATE TABLE garde_manger
(
    ingredient text,
    quantite integer,
    unite text
);

INSERT INTO recettes VALUES
  ('Curry de pois chiches', 'pois chiches', 400, 'g'),
  ('Curry de pois chiches', 'lait de coco', 200, 'ml'),
  ('Curry de pois chiches', 'riz', 150, 'g'),
  ('Curry de pois chiches', 'oignons', 1, 'pièce'),
  ('Pâtes au pesto', 'pâtes', 200, 'g'),
  ('Pâtes au pesto', 'pesto', 100, 'g'),
  ('Pâtes au pesto', 'parmesan', 40, 'g'),
  ('Saumon et riz', 'saumon', 2, 'pièce'),
  ('Saumon et riz', 'riz', 150, 'g'),
  ('Saumon et riz', 'citrons', 1, 'pièce'),
  ('Soupe de légumes', 'carottes', 4, 'pièce'),
  ('Soupe de légumes', 'pommes de terre', 3, 'pièce'),
  ('Soupe de légumes', 'oignons', 1, 'pièce'),
  ('Salade de lentilles', 'lentilles', 200, 'g'),
  ('Salade de lentilles', 'carottes', 2, 'pièce'),
  ('Salade de lentilles', 'oignons', 1, 'pièce');

INSERT INTO garde_manger VALUES
  ('riz', 200, 'g'),
  ('pâtes', 200, 'g'),
  ('pois chiches', 400, 'g'),
  ('lait de coco', 0, 'ml'),
  ('oignons', 3, 'pièce'),
  ('parmesan', 25, 'g'),
  ('carottes', 2, 'pièce'),
  ('lentilles', 500, 'g');

-- Trois dîners d'essai dans l'agenda, sans doublon si tu relances le fichier.
DELETE FROM agenda WHERE type = 'repas';
INSERT INTO agenda (jour, heure, titre, type, duree_min, pour_qui) VALUES
  ('2026-11-25', '19:30', 'Curry de pois chiches', 'repas', 60, 'foyer'),
  ('2026-11-27', '19:00', 'Pâtes au pesto', 'repas', 45, 'foyer'),
  ('2026-11-29', '19:30', 'Saumon et riz', 'repas', 60, 'foyer');