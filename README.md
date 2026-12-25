<h1 align="center"><img src="images/logo.png" width="420" alt="board-talk"></h1>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"></a> <img src="https://img.shields.io/badge/Claude%20Code-plugin-D97757" alt="Claude Code plugin"> <img src="https://img.shields.io/badge/version-0.2.0-brightgreen" alt="version 0.2.0"></p>

<p align="center"><strong>Claude との相談を、チャットの長文ではなく、ホワイトボードの上で。</strong><br><a href="README.en.md">English</a></p>

<p align="center"><img src="images/hero-ja.svg" width="100%" alt="board-talk を使っている画面のイメージ。左のチャットには 1 行ずつ、右のホワイトボードには問いから枝で伸びた表と図"></p>

<p align="center"><sub>説明用のイメージです。実際の画面とは細部が異なります。</sub></p>

話の出発点を 1 つボードに置くところから始まります。問いでも、テーマでも、考えかけの案でもかまいません。気になったところにコメントすると、Claude がそこから枝を伸ばして答えます。答えは、中身に合わせて、ノード、図、表、スケッチ、埋め込みのドキュメントなどの形になります。チャットに返ってくるのは 1 行だけです。

作った背景と、使ってみて変わったことは、Zenn の記事に書きました：[チャットで脳がパンクするので、Claudeとホワイトボードで話せるようにした](https://zenn.dev/handy_inc/articles/board-talk-intro)

## こんな人に

- チャットの長文を読むのがつらい。
- 話が進むと、どの話がどこから出たのか分からなくなる。
- 文章より、図や表で見たほうが考えやすい。

## 必要なもの

- Claude Code
- Claude のホワイトボード（Whiteboard 型の Artifact）が使えること

## 入れ方

Claude Code のプラグインとして入れます。2 行で終わります。初期設定は要りません。

```bash
claude plugin marketplace add s-kojima1227/board-talk
claude plugin install board-talk@board-talk
```

## 使い方

<p align="center"><img src="images/usage-ja.svg" width="100%" alt="使い方の 4 コマ。チャットで頼む、出発点が 1 つ置かれる、コメントすると枝が伸びる、繰り返して散らかったら整理する"></p>

1. Claude に「ボードで相談したい：（相談したいこと）」と言います。
2. Claude がボードを作り、話の出発点を 1 つ置きます。
3. ボードの気になったところにコメントして、Claude に送ります。答えは、その場所から枝で伸びます。
4. これを繰り返します。散らかってきたら、囲んで「ここを整理して」とコメントします。

## 自分のパターンを登録する

「こういう依頼のときは、こう描いてほしい」という好みを、パターンとして登録できます。たとえば「案を比べるときは表にする」「手順を聞いたときは左から右への流れ図にする」「調べた結果は、確かめたことと確かめていないことを色で分ける」のようなものです。board-talk は対話の決まりだけを持つ土台で、題材ごとの描き方は、使う人が足していきます。

<p align="center"><img src="images/patterns-ja.svg" width="100%" alt="パターンのしくみ。name・when・how を登録する、対話の最初に読み込む、依頼が when に合うか見る、how のとおりに描く。保存先は自分用とプロジェクト用"></p>

board-talk が用意するのは、次の 3 つだけです。パターンの中身をどう決めるか、いつどうやって登録するかは、使う人に任せています。

<details>
<summary>くわしく（パターンの形、スクリプト、保存される場所）</summary>

**1. パターンの形**

項目は 3 つで、どれも必須です。

| 項目 | 中身 |
| --- | --- |
| `name` | 呼び名 |
| `when` | いつ使うか |
| `how` | 描き方（並べ方、色の意味、終わりの形など） |

1 つのパターンは 1 つのフォルダです。文章だけでは決めきれないときは、描くスクリプトや見本の図などを、同じフォルダに置けます。

```
patterns/
  進み具合/
    pattern.json   … name・when・how
    board.py       … 一緒に置いたファイル（なくてもよい）
```

**2. 登録・一覧・表示・削除のスクリプト**

[skills/board-talk/scripts/patterns.py](skills/board-talk/scripts/patterns.py) です。必須の項目が空のものは登録を断ります。スキルを読み込んだ Claude は、このスクリプトを確認なしで実行できます。パターンと一緒に置いたスクリプトは対象外で、動かすときは Claude Code のふつうの許可の手順になります。

**3. 読み込み**

ボードで対話を始めるときに、登録されているパターンが読み込まれます。対話の途中で登録したパターンも、次の答えから使われます。依頼がパターンの `when` に合うと、その `how` に従って描かれます。

保存される場所は 2 つあります。同じ名前があれば、プロジェクト用が優先されます。

- 自分用：プラグインのデータ置き場（プラグインを更新しても残ります。プラグインを消すと一緒に消えます）
- プロジェクト用：`<リポジトリ>/.claude/board-talk/patterns/`（リポジトリに入れて、チームで共有できます）

パターンを扱うスクリプトは Python 3 で動きます。Python 3 がない環境では、パターンなしで動きます。

</details>

## 進め方の決まり

スキルが Claude に求めているのは、次のことです。全文は [skills/board-talk/SKILL.md](skills/board-talk/SKILL.md) にあります。

- 小さく始める。最初は出発点を 1 つだけ置く。
- やり取りは枝でつなぐ。コメントした場所から答えが伸びる。
- 答えの形は、その場で選ぶ。伝わるなら、図でも表でもスケッチでもよい。
- 一度描いたやり取りは書き換えない。訂正や決定は、枝を伸ばして書く。
- チャットには 1 行だけ返す。
- 調べものは、ボードから離れずに済ませる。

## 近いものとの違い

- キャンバス上で AI との会話を枝分かれさせる道具（Obsidian のプラグイン、Flowith など）は、答えが文章のノードになります。board-talk は、答えの形を中身に合わせて選びます。
- 図を描くための連携（Excalidraw、tldraw、FigJam、Miro など）は、図を作る道具で、対話はチャットに残ります。board-talk では、対話そのものがボードの上で進みます。

## ライセンス

[MIT](LICENSE)
