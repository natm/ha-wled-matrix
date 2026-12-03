# Christmas screen

Animated festive scenes: a different one each day of December, or one you choose. It needs no entities.

31 scenes, one for each day. They are all animated under [Scenes](#scenes) below.

```yaml
    christmas:
      christmas:          # a different scene each day, 1 to 31 December
      dwell: 30
```

```yaml
    skaters:
      christmas:
        style: skating    # always this scene, all year
```

| Option | Default | What it does |
|---|---|---|
| `style` | none | The scene to show. Without it, the day of the month picks one |
| `frame_rate` | `10` | Frames a second while showing; set it lower to save CPU (the generic option, defaulted for this screen) |

## Which day shows what

Without `style` the screen is in the rotation **in December only**; the rest of the year it is skipped, so it can stay
in a matrix's `screens` list. Pinning it, or previewing it in the live view, works all year and shows the scene for
today's day of the month.

The days are the scene names put in the order of their SHA-256 hashes, so every scene shows once from the 1st to the
31st, in a mixed order that is the same every year and does not change when AppDaemon restarts.

## Scenes

In calendar order. The name under each is its `style` value.

<table>
<tr>
<td align="center"><img src="../christmas/crackers.gif" width="192" alt="crackers"><br>1 Dec · <code>crackers</code></td>
<td align="center"><img src="../christmas/train.gif" width="192" alt="train"><br>2 Dec · <code>train</code></td>
<td align="center"><img src="../christmas/stockings.gif" width="192" alt="stockings"><br>3 Dec · <code>stockings</code></td>
<td align="center"><img src="../christmas/robin.gif" width="192" alt="robin"><br>4 Dec · <code>robin</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/diva.gif" width="192" alt="diva"><br>5 Dec · <code>diva</code></td>
<td align="center"><img src="../christmas/icon_santa.gif" width="192" alt="icon_santa"><br>6 Dec · <code>icon_santa</code></td>
<td align="center"><img src="../christmas/snowman.gif" width="192" alt="snowman"><br>7 Dec · <code>snowman</code></td>
<td align="center"><img src="../christmas/chimney.gif" width="192" alt="chimney"><br>8 Dec · <code>chimney</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/snowball_fight.gif" width="192" alt="snowball_fight"><br>9 Dec · <code>snowball_fight</code></td>
<td align="center"><img src="../christmas/decorate.gif" width="192" alt="decorate"><br>10 Dec · <code>decorate</code></td>
<td align="center"><img src="../christmas/gingerbread.gif" width="192" alt="gingerbread"><br>11 Dec · <code>gingerbread</code></td>
<td align="center"><img src="../christmas/post.gif" width="192" alt="post"><br>12 Dec · <code>post</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/sleigh_moon.gif" width="192" alt="sleigh_moon"><br>13 Dec · <code>sleigh_moon</code></td>
<td align="center"><img src="../christmas/carols.gif" width="192" alt="carols"><br>14 Dec · <code>carols</code></td>
<td align="center"><img src="../christmas/turkey.gif" width="192" alt="turkey"><br>15 Dec · <code>turkey</code></td>
<td align="center"><img src="../christmas/icon_tree.gif" width="192" alt="icon_tree"><br>16 Dec · <code>icon_tree</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/pudding.gif" width="192" alt="pudding"><br>17 Dec · <code>pudding</code></td>
<td align="center"><img src="../christmas/nativity.gif" width="192" alt="nativity"><br>18 Dec · <code>nativity</code></td>
<td align="center"><img src="../christmas/candles.gif" width="192" alt="candles"><br>19 Dec · <code>candles</code></td>
<td align="center"><img src="../christmas/tree_felling.gif" width="192" alt="tree_felling"><br>20 Dec · <code>tree_felling</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/skating.gif" width="192" alt="skating"><br>21 Dec · <code>skating</code></td>
<td align="center"><img src="../christmas/toy_factory.gif" width="192" alt="toy_factory"><br>22 Dec · <code>toy_factory</code></td>
<td align="center"><img src="../christmas/santa_stuck.gif" width="192" alt="santa_stuck"><br>23 Dec · <code>santa_stuck</code></td>
<td align="center"><img src="../christmas/snow_globe.gif" width="192" alt="snow_globe"><br>24 Dec · <code>snow_globe</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/icon_snowman.gif" width="192" alt="icon_snowman"><br>25 Dec · <code>icon_snowman</code></td>
<td align="center"><img src="../christmas/market.gif" width="192" alt="market"><br>26 Dec · <code>market</code></td>
<td align="center"><img src="../christmas/church_bells.gif" width="192" alt="church_bells"><br>27 Dec · <code>church_bells</code></td>
<td align="center"><img src="../christmas/icon_bell.gif" width="192" alt="icon_bell"><br>28 Dec · <code>icon_bell</code></td>
</tr>
<tr>
<td align="center"><img src="../christmas/icon_gingerbread.gif" width="192" alt="icon_gingerbread"><br>29 Dec · <code>icon_gingerbread</code></td>
<td align="center"><img src="../christmas/reindeer_run.gif" width="192" alt="reindeer_run"><br>30 Dec · <code>reindeer_run</code></td>
<td align="center"><img src="../christmas/icon_reindeer.gif" width="192" alt="icon_reindeer"><br>31 Dec · <code>icon_reindeer</code></td>
</tr>
</table>

The scenes are drawn for a 64x64 matrix; on another size the picture is centred and the edges cropped. At night the
screen is dimmed like any other and holds still.

Back to the [README](../../README.md#configuration).
