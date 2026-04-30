# 🎯 Polkadot Score Calculator

`index.md` – challenge statement and canonical ASCII art input.

Compute a  score from ASCII art based on eyes (•), lips (;), and polka dots (O).

# 🚀 Usage
python main.py            # uses text.txt
python main.py input.txt  # custom file

# 🧠 Logic
- Find first line (top half) with ≥ 2 `•` → eyes
- Line below → detect `;` → lips range
- Count `O` (polkadots):
    - inside lips
    - outside lips

```
Score = Num Polkadots Outside the Lips Range + (Num Polkadots Inside the Lips Range) * (Num Chars Used to Represent Angelica's Pupils)

```

# Output

- Num Polkadots Outside the Lips Range : `20`
- Num Polkadots Inside the Lips Range : `22`
- Num of chars used to represent Angelica's Pupils : `2`

```
Score = 20 + 22*2 = 64
```





