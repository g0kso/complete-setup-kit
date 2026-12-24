# Kilit satırı

`<kilit-klasörü>/owner.txt` tek satırdır:

```
<ad> | <iş> | <QUIET ya da LOAD> | <başlangıç> | <en geç bitiş>
```

| Alan | Kural |
|---|---|
| `<ad>` | Kilidi alan sohbetin adı. Kapıya verilen adla aynı; içinde dikey çizgi olmaz |
| `<iş>` | Ne koşuyor, birkaç sözcük |
| `QUIET` / `LOAD` | `QUIET`: ölçüm var, hafif iş de bekler. `LOAD`: ağır iş var, hafif iş sürebilir |
| `<başlangıç>` | Ölçülmüş saat |
| `<en geç bitiş>` | Geçerse sahibi kilidi bırakır ya da satırı yeniler |

Sıra dosyası: `<kilit-kökü>/queue/<unix-saniye>-<ad>` (boş dosya)

Bırakırken: sıra dosyası, sonra `owner.txt`, sonra klasör.
