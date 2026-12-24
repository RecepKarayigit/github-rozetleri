# github-rozetleri

Bir GitHub profilinde görünen rozetleri ve kademelerini listeleyen küçük bir araç.
Python dışında bir şey gerekmez.

```
python rozetler.py torvalds
python rozetler.py torvalds --json
```

GitHub rozetler için bir API sunmadığından araç herkese açık profil sayfasını okur.
Sayfanın yapısı değişirse çalışmayabilir. Gizlenen rozetler görünmez.

Testler: `python -m unittest`