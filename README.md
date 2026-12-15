<div align="center">

<img src="docs/img/card-duel.gif" alt="Pixel art of a classic cartoon mouse and a person trading cards under a lamp, with a constellation shaped like a rising price chart and a stack of sealed booster boxes" width="100%">

# Lorcana price prediction

Which trading card products gain value, and when is it worth buying to resell?

<br>

<img src="docs/img/findings.png" alt="Three pixel cards. Booster box still in the Core format, 1.78 times its launch price. Booster box after rotation, 1.25 times. Single card, 0.75 times." width="620">

<sub>Typical price in December 2026 as a multiple of each product's own launch price.</sub>

</div>

<br>

## The backdrop

Disney Lorcana is a trading card game launched in 2023, with fifteen sets released so far. Many players buy sealed boxes believing they will be worth more one day, yet some sets climb while others sit below their purchase price for years, so picking by gut feeling often leaves the buyer with idle stock.

<p align="center"><img src="docs/img/sets.webp" alt="Booster boxes of the 15 Disney Lorcana sets, from The First Chapter to Into the Inkdark" width="600"></p>

## The goal

I wanted to replace that gut feeling with evidence, using real market data to learn whether reselling booster boxes or single cards pays off and which signal marks the right moment to buy.

## The approach

I built a Python pipeline that collects price history from TCGplayer, the largest card marketplace in the United States, and organizes 135 thousand monthly records for more than 4 thousand products, from March 2024 to December 2026. Those prices were then matched against game events such as set releases, reprints and rotations of the competitive format.

One method choice shaped the whole reading. Instead of the manufacturer's suggested price, which the market rarely follows, every product is compared with its own price in its launch month, which shows the real return for someone who bought at the time.

Everything ends up in interactive pages where you can filter by set and rarity and drag between two dates to measure the gain or loss.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/cards-dark.png">
  <img src="docs/img/cards-light.png" alt="Card price chart with a dragged selection showing a 51% rise between Sep/25 and Nov/26" width="800">
</picture>
<br><sub>Enchanted and Iconic cards, with a drag between Sep/25 and Nov/26 measuring a 51% rise.</sub>
</p>

## What the numbers showed

**Rotation was the clearest trigger.** When the older sets stopped being legal for tournaments in July 2026, boxes in every group jumped at once and stayed above their launch price.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/rotation-dark.png">
  <img src="docs/img/rotation-light.png" alt="Median booster box price divided by launch price, by rotation group" width="800">
</picture>
</p>

**Sets that stay in the format gain the most.** Boxes still legal for tournaments ended 2026 at 1.78 times their launch price, against about 1.25 times for those already rotated out, since they keep drawing players and collectors at once.

**Single cards tend to lose value.** The typical card closed the period at 0.75 times its launch price, with 68% of cards below where they started.

So the sealed box is the most promising product to resell, while single cards work better as an opportunistic buy after a drop. The history still covers only 34 months and two rotations, and the first rotation did not repeat the rise of the second, so this is a strong trend that needs more cycles before it becomes a rule.

<details>
<summary><b>Every booster box, month by month</b></summary>
<br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/heatmap-dark.png">
  <img src="docs/img/heatmap-light.png" alt="Heatmap of each booster box price relative to retail, month by month" width="800">
</picture>
</details>

## Explore it

Clone the repository and open `index.html` in a browser. The pages run locally with no server and no dependencies, and their text is in Portuguese. The [technical documentation](docs/README.md) covers the architecture, the data schema, the method decisions and how to rebuild everything from scratch.

<br>

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black" alt="JavaScript"> <img src="https://img.shields.io/badge/charts-SVG-FFB13B" alt="SVG"></p>

<p align="center"><sub>The pixel mouse is drawn after the 1928 public domain cartoon. Box images come from TCGplayer listings and belong to their owners. This is an independent study with no affiliation to Disney or Ravensburger.</sub></p>
