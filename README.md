<div align="center">

<img src="docs/img/card-duel.gif" alt="Pixel art of a classic cartoon mouse and a person playing cards at a table at night" width="576">

# Lorcana, prices and resale

**Which trading card products gain value, and when is it worth buying to resell?**

<img src="docs/img/sets.jpg" alt="Booster boxes of the 15 Disney Lorcana sets, from The First Chapter to Into the Inkdark" width="800">

</div>

## The backdrop

Disney Lorcana is a trading card game launched in 2023, and many players buy sealed boxes believing they will be worth more in the future. Some sets do climb, but others sit below the purchase price for years, so whoever picks by gut feeling often ends up with idle stock.

## The goal

I wanted to replace that gut feeling with evidence. The aim was to find out, using real market data, whether buying booster boxes or single cards to resell actually pays off, and which signal points to the right moment to buy.

## The approach

I built a Python pipeline that collects price history from TCGplayer, the largest card marketplace in the United States, and organizes 135 thousand monthly records for more than 4 thousand products, from March 2024 to December 2026. I then matched those prices against game events such as set releases, reprints and rotations of the competitive format.

One method choice changed the reading. Instead of comparing against the manufacturer's suggested price, which the market rarely follows, I compared each product with its own price in its launch month, which shows the real return for someone who bought at the time.

Finally, I turned everything into interactive pages where you can filter by set and rarity and drag the mouse between two dates to measure the gain or loss.

<p align="center"><img src="docs/img/cards.png" alt="Card price chart with a dragged selection showing a 51% rise between Sep/25 and Nov/26" width="800"><br><sub>Dragging between two months measures the change. Here, Enchanted and Iconic cards rose 51% between Sep/25 and Nov/26.</sub></p>

## What the numbers showed

**The rotation of the competitive format was the clearest trigger.** When the older sets stopped being legal for tournaments, in July 2026, boxes in every group jumped at once and stayed above their launch price.

<p align="center"><img src="docs/img/rotation.png" alt="Median booster box price divided by launch price, by rotation group" width="800"></p>

**Sets that stay in the format gain the most.** In December 2026, the typical box from sets still legal for tournaments was worth 1.78 times its launch price, against about 1.25 times for sets that had already rotated out, because they keep drawing players and collectors at the same time.

**Single cards tend to lose value.** The typical card ended the period at 0.75 times its launch price, and 68% of them were below their starting value.

The practical takeaway is that the sealed box is the most promising product to resell, while single cards work better as an opportunistic buy after the price has dropped. Even so, the history covers only 34 months and two rotations, and the first rotation did not repeat the rise seen in the second, so I treat this pattern as a strong trend that needs more cycles before it becomes a rule.

<details>
<summary><b>See the heatmap of every booster box</b></summary>
<br>
<img src="docs/img/heatmap.png" alt="Heatmap of each booster box price relative to retail, month by month" width="800">
</details>

## Explore it

Clone the repository and open `index.html` in a browser, since the pages run locally with no server and no dependencies. The pages themselves are in Portuguese. The [technical documentation](docs/README.md) covers the architecture, the data schema, the method decisions and how to rebuild everything from scratch.

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black" alt="JavaScript"> <img src="https://img.shields.io/badge/charts-SVG-FFB13B" alt="SVG"></p>

<sub>The pixel mouse is drawn after the 1928 public domain cartoon. Box images come from TCGplayer listings and belong to their respective owners. This is an independent study with no affiliation to Disney or Ravensburger.</sub>
