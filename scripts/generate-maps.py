#!/usr/bin/env python3
"""
流星のロックマン3 エリア別マップ攻略ページ・SVG接続図 ジェネレータ

使い方（リポジトリルートから実行）:
    python3 scripts/generate-maps.py

処理内容:
    content/docs/ 配下の既存データベース（ウイルス・ボスキャラ・ライブラリ・
    HPメモリ・アビリティ・ウォーロックの武器・ショップ・サブイベント等）を
    エリア別に逆引き集計し、以下を自動生成・更新します。
      - content/docs/マップ/_index.md（ワールド接続 SVG 図＋地域ナビ）
      - content/docs/マップ/<地域名>/_index.md（地域別 SVG 接続図＋エリア詳細）

エリア構造を変更したい場合は、本ファイル内の REGIONS / ALIASES を編集して
再実行してください。
"""

import os
import re
import html
import unicodedata
from collections import defaultdict

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content", "docs")

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    return s.replace("　", " ").strip()

def strip_md_links(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)

def hugo_anchor(text):
    t = text.strip().lower()
    t = re.sub(r'[・（）()「」『』！!？?：:～〜/／、。,.]', '', t)
    t = re.sub(r'\s+', '-', t)
    return t

REGIONS = [
    {
        "slug": "コダマタウン",
        "title": "コダマタウン",
        "seoTitle": "【流星のロックマン3】コダマタウン・コダマ小学校のマップ攻略（ウイルス・入手アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン3』コダマタウン、スバルの家、BIGWAVE、コダマ小学校（1F・2F・科学部部室・屋上・ロケットの電脳1・2）の接続図と逆引き攻略まとめ。",
        "weight": 10,
        "summary": "スバルの家・BIGWAVE・コダマ小学校・ロケットの電脳1〜2。スペード・マグネッツ戦や序盤のHPメモリ・依頼を収録。",
        "tree": [
            ("コダマタウン", None),
            ("スバルのリビング", "コダマタウン"),
            ("スバルのへや", "スバルのリビング"),
            ("コントロールパネルのノイズ", "スバルのリビング"),
            ("委員長のへや", "コダマタウン"),
            ("ゴン太のへや", "コダマタウン"),
            ("ゴン太のベッドのノイズ", "ゴン太のへや"),
            ("キザマロのへや", "コダマタウン"),
            ("BIGWAVE", "コダマタウン"),
            ("1Fろうか", "コダマタウン"),
            ("トロフィーの電脳", "1Fろうか"),
            ("校長のぞうのノイズ", "1Fろうか"),
            ("2Fろうか", "1Fろうか"),
            ("5-A", "2Fろうか"),
            ("きょうたくのノイズ", "5-A"),
            ("かがくぶぶしつ", "1Fろうか"),
            ("ロケットの電脳1", "かがくぶぶしつ"),
            ("ロケットの電脳2", "ロケットの電脳1"),
            ("チョウのひょうほんの電脳", "かがくぶぶしつ"),
            ("おくじょう", "1Fろうか"),
            ("水やりシステムの電脳", "おくじょう"),
            ("きねんじゅの電脳", "おくじょう"),
            ("バスケゴールのノイズ", "おくじょう"),
            ("あんないじょの電脳", "コダマタウン"),
            ("委員長のいえの電脳", "コダマタウン"),
            ("コダマタウンのかいさつの電脳", "コダマタウン"),
            ("校門の電脳", "コダマタウン"),
            ("犬ごやのノイズ", "コダマタウン"),
        ],
        "external_links": [
            ("コダマタウン", "ノイズウェーブ1 / ニホンのコスモウェーブ1", "../コスモウェーブ-ノイズウェーブ/"),
        ],
        "subevent_regions": ["コダマタウン"],
    },
    {
        "slug": "スピカモール",
        "title": "スピカモール",
        "seoTitle": "【流星のロックマン3】スピカモールのマップ攻略（ウイルス・ボス・入手アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン3』スピカモール、イベントかいじょう、だがしショップ、ぼうさいシステムの電脳などのエリア接続図、出現ウイルス、HPメモリ、ショップ逆引きまとめ。",
        "weight": 20,
        "summary": "イベントかいじょう・だがしショップ・ぼうさいシステムの電脳など。電波商人やシップウノピアス入手先を収録。",
        "tree": [
            ("スピカモール", None),
            ("イベントかいじょう", "スピカモール"),
            ("スピモくんの電脳", "イベントかいじょう"),
            ("シューティングゲームの電脳", "イベントかいじょう"),
            ("しょうめいのノイズ", "イベントかいじょう"),
            ("だがしショップ", "スピカモール"),
            ("ガムじはんきの電脳", "だがしショップ"),
            ("ゲームのノイズ", "だがしショップ"),
            ("はいしゃの電脳", "スピカモール"),
            ("ゴミばこの電脳", "スピカモール"),
            ("ぼうさいシステムの電脳", "スピカモール"),
            ("ショーウィンドウのノイズ", "スピカモール"),
            ("だんしトイレのノイズ", "スピカモール"),
        ],
        "external_links": [],
        "subevent_regions": ["スピカモール"],
    },
    {
        "slug": "オクダマスタジオ",
        "title": "オクダマスタジオ",
        "seoTitle": "【流星のロックマン3】オクダマスタジオ・とくせつステージのマップ攻略｜CHIPCOM",
        "desc": "『流星のロックマン3』オクダマスタジオ、スタジオかんない、とくせつステージ（電脳1〜3）のエリア接続図、出現ウイルス、ボス、HPメモリ、武器・カード逆引きまとめ。",
        "weight": 30,
        "summary": "スタジオかんない・とくせつステージ（電脳1〜3）。ダイヤ・アイスバーン戦やサブカードショップ、武器入手先を収録。",
        "tree": [
            ("オクダマスタジオ", None),
            ("スタジオかんない", "オクダマスタジオ"),
            ("こものとだなの電脳", "スタジオかんない"),
            ("ちょうせいモニターの電脳", "スタジオかんない"),
            ("オブジェのノイズ", "スタジオかんない"),
            ("とくせつステージ", "オクダマスタジオ"),
            ("とくせつステージの電脳1", "とくせつステージ"),
            ("とくせつステージの電脳2", "とくせつステージの電脳1"),
            ("とくせつステージの電脳3", "とくせつステージの電脳2"),
            ("カードベンダーの電脳", "とくせつステージ"),
            ("木のノイズ", "とくせつステージ"),
            ("セットの電脳", "オクダマスタジオ"),
            ("オクダマスタジオのかいさつの電脳", "オクダマスタジオ"),
            ("スタントカーの電脳", "オクダマスタジオ"),
            ("すいしつせいぎょそうちのノイズ", "オクダマスタジオ"),
            ("テニスコートのノイズ", "オクダマスタジオ"),
        ],
        "external_links": [
            ("オクダマスタジオ", "ノイズウェーブ1", "../コスモウェーブ-ノイズウェーブ/"),
            ("とくせつステージ", "ノイズウェーブ2", "../コスモウェーブ-ノイズウェーブ/"),
        ],
        "subevent_regions": ["オクダマスタジオ"],
    },
    {
        "slug": "シーサーアイランド",
        "title": "シーサーアイランド",
        "seoTitle": "【流星のロックマン3】シーサーアイランド・シーサーじょうのマップ攻略｜CHIPCOM",
        "desc": "『流星のロックマン3』シーサーアイランド、シーサーじょう、かんきょうシステムの電脳1〜3、ビーチのエリア接続図、出現ウイルス、ボス、HPメモリ・武器逆引きまとめ。",
        "weight": 40,
        "summary": "シーサーじょう・かんきょうシステムの電脳1〜3・ビーチ。クラブ・ストロング戦やスイリュウノキバ・クイックリングを収録。",
        "tree": [
            ("シーサーアイランド", None),
            ("シーサーじょう", "シーサーアイランド"),
            ("かんきょうシステムの電脳1", "シーサーじょう"),
            ("かんきょうシステムの電脳2", "かんきょうシステムの電脳1"),
            ("かんきょうシステムの電脳3", "かんきょうシステムの電脳2"),
            ("ねったいぎょディスプレイのノイズ", "シーサーじょう"),
            ("アイランドディスプレイの電脳", "シーサーじょう"),
            ("ビーチ", "シーサーアイランド"),
            ("ドラゴンぞうの電脳", "ビーチ"),
            ("いしがきの電脳", "ビーチ"),
            ("シーサーだいざの電脳", "シーサーアイランド"),
            ("やたいの電脳", "シーサーアイランド"),
            ("ふねのノイズ", "シーサーアイランド"),
        ],
        "external_links": [
            ("シーサーアイランド", "ノイズウェーブ1 / ニホンのコスモウェーブ1", "../コスモウェーブ-ノイズウェーブ/"),
        ],
        "subevent_regions": ["シーサーアイランド"],
    },
    {
        "slug": "WAXAニホンしぶ",
        "title": "WAXAニホンしぶ",
        "seoTitle": "【流星のロックマン3】WAXAニホンしぶ・メテオサーバーのマップ攻略｜CHIPCOM",
        "desc": "『流星のロックマン3』WAXAニホンしぶ、サテラポリスほんぶ、しれいしつ、メインコンピューターの電脳、メテオサーバー1〜3のエリア接続図と出現ボス・ウイルス・アイテムまとめ。",
        "weight": 50,
        "summary": "サテラポリスほんぶ・しれいしつ・デンパくんスクエア・終盤ダンジョンのメテオサーバー1〜3を収録。",
        "tree": [
            ("WAXAニホンしぶ", None),
            ("サテラポリスほんぶ", "WAXAニホンしぶ"),
            ("しれいしつ", "サテラポリスほんぶ"),
            ("かんりモニターの電脳", "しれいしつ"),
            ("メインコンピューターの電脳", "しれいしつ"),
            ("サボテンのノイズ", "しれいしつ"),
            ("あんないばんの電脳", "サテラポリスほんぶ"),
            ("デスクの電脳", "サテラポリスほんぶ"),
            ("せかいちずのノイズ", "サテラポリスほんぶ"),
            ("小がたアンテナの電脳", "WAXAニホンしぶ"),
            ("デンパくんスクエア", "WAXAニホンしぶ"),
            ("メテオサーバー1", "WAXAニホンしぶ"),
            ("メテオサーバー2", "メテオサーバー1"),
            ("メテオサーバー3", "メテオサーバー2"),
        ],
        "external_links": [
            ("WAXAニホンしぶ", "ノイズウェーブ3・4 / ニホンのコスモウェーブ1", "../コスモウェーブ-ノイズウェーブ/"),
        ],
        "subevent_regions": ["WAXAニホンしぶ"],
    },
    {
        "slug": "コスモウェーブ-ノイズウェーブ",
        "title": "コスモウェーブ・ノイズウェーブ・ブラックホールサーバー",
        "seoTitle": "【流星のロックマン3】ノイズウェーブ・コスモウェーブ・ブラックホールサーバー攻略｜CHIPCOM",
        "desc": "『流星のロックマン3』ニホン・外宇宙・FM星のコスモウェーブ、オービタルベース、ノイズウェーブ1〜6、ちかシェルター、クリムゾンこうじょう、ブラックホールサーバー1・2の逆引き攻略まとめ。",
        "weight": 60,
        "summary": "全エリアを結ぶコスモウェーブ・ノイズウェーブ1〜6、ディーラーアジト、クリア後最深部ブラックホールサーバー1・2を網羅。",
        "tree": [
            ("ニホンのコスモウェーブ1", None),
            ("ニホンのコスモウェーブ2", "ニホンのコスモウェーブ1"),
            ("オービタルベース", "ニホンのコスモウェーブ2"),
            ("ノイズウェーブ1", None),
            ("ノイズウェーブ2", "ノイズウェーブ1"),
            ("ちかシェルター", "ノイズウェーブ2"),
            ("エアダクトの電脳", "ちかシェルター"),
            ("キングウォールの電脳", "ちかシェルター"),
            ("くうちょうかんりシステムの電脳", "ちかシェルター"),
            ("木ばこのノイズ", "ちかシェルター"),
            ("クリムゾンこうじょう", "ちかシェルター"),
            ("クリムゾンタンクの電脳", "クリムゾンこうじょう"),
            ("けいそくそうちの電脳", "クリムゾンこうじょう"),
            ("クリムゾンマシンの電脳1", "クリムゾンこうじょう"),
            ("クリムゾンマシンの電脳2", "クリムゾンこうじょう"),
            ("クリムゾンマシンの電脳3", "クリムゾンこうじょう"),
            ("ディーラーアジト", "クリムゾンこうじょう"),
            ("ノイズウェーブ3", None),
            ("ノイズウェーブ4", None),
            ("ノイズウェーブ5", "ノイズウェーブ4"),
            ("そとうちゅうのコスモウェーブ1", "ノイズウェーブ5"),
            ("そとうちゅうのコスモウェーブ2", "そとうちゅうのコスモウェーブ1"),
            ("ノイズウェーブ6", "ノイズウェーブ4"),
            ("FM星のコスモウェーブ1", "ノイズウェーブ6"),
            ("FM星のコスモウェーブ2", "FM星のコスモウェーブ1"),
            ("FM星のコスモウェーブ3", "FM星のコスモウェーブ2"),
            ("ブラックホールサーバー1", "FM星のコスモウェーブ3"),
            ("ブラックホールサーバー2", "ブラックホールサーバー1"),
        ],
        "external_links": [
            ("ノイズウェーブ3", "メテオサーバー1〜3（WAXAニホンしぶ）", "../WAXAニホンしぶ/"),
        ],
        "subevent_regions": [],
    },
]

# Build aliases for ryusei3
ALIASES = {
    "ブラックホールサーバー1": ["ブラックホールサーバー1", "ブラックホールサーバー"],
    "ブラックホールサーバー2": ["ブラックホールサーバー2"],
    "FM星のコスモウェーブ1": ["FM星のコスモウェーブ1"],
    "FM星のコスモウェーブ2": ["FM星のコスモウェーブ2"],
    "FM星のコスモウェーブ3": ["FM星のコスモウェーブ3"],
    "そとうちゅうのコスモウェーブ1": ["そとうちゅうのコスモウェーブ1", "外宇宙のコスモウェーブ1", "外宇宙のコスモウェーブ"],
    "そとうちゅうのコスモウェーブ2": ["そとうちゅうのコスモウェーブ2", "外宇宙のコスモウェーブ2"],
    "ニホンのコスモウェーブ1": ["ニホンのコスモウェーブ1", "にほんのコスモウェーブ1", "コスモウェーブ1"],
    "ニホンのコスモウェーブ2": ["ニホンのコスモウェーブ2", "にほんのコスモウェーブ2", "コスモウェーブ2"],
    "オービタルベース": ["オービタルベース", "せつぞく口のノイズ"],
    "ノイズウェーブ1": ["ノイズウェーブ1"],
    "ノイズウェーブ2": ["ノイズウェーブ2"],
    "ノイズウェーブ3": ["ノイズウェーブ3"],
    "ノイズウェーブ4": ["ノイズウェーブ4"],
    "ノイズウェーブ5": ["ノイズウェーブ5"],
    "ノイズウェーブ6": ["ノイズウェーブ6"],
    "メテオサーバー1": ["メテオサーバー1"],
    "メテオサーバー2": ["メテオサーバー2"],
    "メテオサーバー3": ["メテオサーバー3"],
    "クリムゾンマシンの電脳1": ["クリムゾンマシンの電脳1"],
    "クリムゾンマシンの電脳2": ["クリムゾンマシンの電脳2"],
    "クリムゾンマシンの電脳3": ["クリムゾンマシンの電脳3"],
    "クリムゾンタンクの電脳": ["クリムゾンタンクの電脳"],
    "けいそくそうちの電脳": ["けいそくそうちの電脳"],
    "クリムゾンこうじょう": ["クリムゾンこうじょう", "クリムゾン工場"],
    "ディーラーアジト": ["ディーラーアジト"],
    "エアダクトの電脳": ["エアダクトの電脳"],
    "キングウォールの電脳": ["キングウォールの電脳"],
    "くうちょうかんりシステムの電脳": ["くうちょうかんりシステムの電脳"],
    "木ばこのノイズ": ["木ばこのノイズ"],
    "ちかシェルター": ["ちかシェルター", "地下シェルター"],
    "かんきょうシステムの電脳1": ["かんきょうシステムの電脳1", "かんきょうシステムの電脳"],
    "かんきょうシステムの電脳2": ["かんきょうシステムの電脳2"],
    "かんきょうシステムの電脳3": ["かんきょうシステムの電脳3"],
    "とくせつステージの電脳1": ["とくせつステージの電脳1"],
    "とくせつステージの電脳2": ["とくせつステージの電脳2"],
    "とくせつステージの電脳3": ["とくせつステージの電脳3"],
    "ロケットの電脳1": ["ロケットの電脳1"],
    "ロケットの電脳2": ["ロケットの電脳2"],
    "スバルのリビング": ["スバルのリビング", "スバルノリビング"],
    "スバルのへや": ["スバルのへや", "スバルの部屋"],
    "コントロールパネルのノイズ": ["コントロールパネルのノイズ"],
    "委員長のへや": ["委員長のへや"],
    "ゴン太のへや": ["ゴン太のへや"],
    "ゴン太のベッドのノイズ": ["ゴン太のベッドのノイズ"],
    "キザマロのへや": ["キザマロのへや"],
    "BIGWAVE": ["BIGWAVE"],
    "トロフィーの電脳": ["トロフィーの電脳"],
    "校長のぞうのノイズ": ["校長のぞうのノイズ"],
    "きょうたくのノイズ": ["きょうたくのノイズ", "教卓のノイズ"],
    "チョウのひょうほんの電脳": ["チョウのひょうほんの電脳"],
    "水やりシステムの電脳": ["水やりシステムの電脳"],
    "きねんじゅの電脳": ["きねんじゅの電脳"],
    "バスケゴールのノイズ": ["バスケゴールのノイズ"],
    "あんないじょの電脳": ["あんないじょの電脳"],
    "委員長のいえの電脳": ["委員長のいえの電脳"],
    "コダマタウンのかいさつの電脳": ["コダマタウンのかいさつの電脳"],
    "校門の電脳": ["校門の電脳"],
    "犬ごやのノイズ": ["犬ごやのノイズ"],
    "1Fろうか": ["1Fろうか"],
    "2Fろうか": ["2Fろうか"],
    "5-A": ["5-A"],
    "かがくぶぶしつ": ["かがくぶぶしつ", "科学部部室"],
    "おくじょう": ["おくじょう", "屋上"],
    "イベントかいじょう": ["イベントかいじょう"],
    "スピモくんの電脳": ["スピモくんの電脳"],
    "シューティングゲームの電脳": ["シューティングゲームの電脳"],
    "しょうめいのノイズ": ["しょうめいのノイズ"],
    "だがしショップ": ["だがしショップ"],
    "ガムじはんきの電脳": ["ガムじはんきの電脳", "ガムのじはんきの電脳"],
    "ゲームのノイズ": ["ゲームのノイズ"],
    "はいしゃの電脳": ["はいしゃの電脳"],
    "ゴミばこの電脳": ["ゴミばこの電脳"],
    "ぼうさいシステムの電脳": ["ぼうさいシステムの電脳", "防災システムの電脳"],
    "ショーウィンドウのノイズ": ["ショーウィンドウのノイズ"],
    "だんしトイレのノイズ": ["だんしトイレのノイズ"],
    "スピカモール": ["スピカモール"],
    "スタジオかんない": ["スタジオかんない"],
    "こものとだなの電脳": ["こものとだなの電脳"],
    "ちょうせいモニターの電脳": ["ちょうせいモニターの電脳"],
    "オブジェのノイズ": ["オブジェのノイズ"],
    "カードベンダーの電脳": ["カードベンダーの電脳"],
    "木のノイズ": ["木のノイズ"],
    "とくせつステージ": ["とくせつステージ"],
    "セットの電脳": ["セットの電脳"],
    "オクダマスタジオのかいさつの電脳": ["オクダマスタジオのかいさつの電脳"],
    "スタントカーの電脳": ["スタントカーの電脳"],
    "すいしつせいぎょそうちのノイズ": ["すいしつせいぎょそうちのノイズ", "すいしつせいぎょしつのノイズ"],
    "テニスコートのノイズ": ["テニスコートのノイズ"],
    "オクダマスタジオ": ["オクダマスタジオ"],
    "ねったいぎょディスプレイのノイズ": ["ねったいぎょディスプレイのノイズ"],
    "アイランドディスプレイの電脳": ["アイランドディスプレイの電脳"],
    "シーサーじょう": ["シーサーじょう", "シーサー城"],
    "ドラゴンぞうの電脳": ["ドラゴンぞうの電脳"],
    "いしがきの電脳": ["いしがきの電脳"],
    "ビーチ": ["ビーチ"],
    "シーサーだいざの電脳": ["シーサーだいざの電脳"],
    "やたいの電脳": ["やたいの電脳"],
    "ふねのノイズ": ["ふねのノイズ"],
    "シーサーアイランド": ["シーサーアイランド"],
    "かんりモニターの電脳": ["かんりモニターの電脳"],
    "メインコンピューターの電脳": ["メインコンピューターの電脳", "メインコンピュータの電脳"],
    "サボテンのノイズ": ["サボテンのノイズ"],
    "しれいしつ": ["しれいしつ", "しれい室"],
    "あんないばんの電脳": ["あんないばんの電脳"],
    "デスクの電脳": ["デスクの電脳"],
    "せかいちずのノイズ": ["せかいちずのノイズ"],
    "サテラポリスほんぶ": ["サテラポリスほんぶ"],
    "小がたアンテナの電脳": ["小がたアンテナの電脳"],
    "デンパくんスクエア": ["デンパくんスクエア"],
    "WAXAニホンしぶ": ["WAXAニホンしぶ", "WAXAにほんしぶ"],
    "コダマタウン": ["コダマタウン"],
}

RULES = []
for area, als in ALIASES.items():
    for a in als:
        RULES.append((len(a), a, area))
RULES.sort(key=lambda x: -x[0])

def match_areas(text):
    t = norm(strip_md_links(text))
    # Handle shorthand like "メテオサーバー1・3" or "ノイズウェーブ1〜3"
    m_multi = re.match(r'^(.+?)([1-6])[・･,、]([1-6])$', t)
    if m_multi:
        base_nm, n1, n2 = m_multi.group(1), m_multi.group(2), m_multi.group(3)
        res = []
        for n in (n1, n2):
            a = match_single(base_nm + n)
            if a:
                res.append(a)
        if res:
            return res
    a = match_single(t)
    return [a] if a else []

def match_single(t):
    for _, alias, area in RULES:
        if alias in t:
            return area
    return None

def parse_tables(md_path):
    lines = open(md_path, encoding="utf-8").read().splitlines()
    tables = []
    cur_h = ""
    i = 0
    while i < len(lines):
        if lines[i].startswith("#"):
            cur_h = strip_md_links(lines[i].lstrip("#").strip())
        if i + 1 < len(lines) and lines[i].strip().startswith("|") and re.match(r'^\s*\|[\s:-]+\|', lines[i + 1]):
            headers = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cols)
                i += 1
            tables.append((cur_h, headers, rows))
            continue
        i += 1
    return tables

data = defaultdict(lambda: {
    "viruses": [],
    "bosses": [],
    "cards": [],
    "hp": [],
    "abilities": [],
    "weapons": [],
    "shops": [],
})
subevents_by_region = defaultdict(list)

# 1. ウイルス (multi-row continuation supported!)
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ウイルス/_index.md")):
    if "ウイルス名" not in hdrs:
        continue
    cur_v, cur_attr, cur_card = "", "", ""
    for r in rows:
        if len(r) < 5:
            continue
        if r[1]:
            cur_v, cur_attr, cur_card = r[1], r[2], r[4]
        if not cur_v or not r[3]:
            continue
        for loc in re.split(r'<br\s*/?>', r[3]):
            loc = loc.strip()
            if not loc:
                continue
            for a in match_areas(loc):
                if not any(x[0] == cur_v for x in data[a]["viruses"]):
                    data[a]["viruses"].append((cur_v, cur_attr, cur_card, ""))

# 2. ボスキャラ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ボスキャラ/_index.md")):
    if "名前" not in hdrs:
        continue
    cur_b, cur_drop = "", ""
    for r in rows:
        if len(r) < 4:
            continue
        if r[1]:
            cur_b, cur_drop = r[1], r[3]
        if not cur_b or not r[2]:
            continue
        for loc in re.split(r'<br\s*/?>', r[2]):
            loc = loc.strip()
            if not loc:
                continue
            for a in match_areas(loc):
                data[a]["bosses"].append((cur_b, loc, cur_drop))

# 3. ライブラリ
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "ライブラリ/_index.md")):
    if "カード名" not in hdrs or "入手先" not in hdrs:
        continue
    ci, si = hdrs.index("カード名"), hdrs.index("入手先")
    ai = hdrs.index("属性") if "属性" in hdrs else -1
    cur_card, cur_attr = "", ""
    for r in rows:
        if len(r) <= max(ci, si):
            continue
        if r[ci]:
            cur_card = r[ci]
            cur_attr = r[ai] if ai != -1 and len(r) > ai else ""
        if not cur_card or not r[si]:
            continue
        for src in re.split(r'<br\s*/?>', r[si]):
            src_clean = strip_md_links(src).strip()
            if not src_clean:
                continue
            if src_clean.startswith(("(初)", "(敵)", "(暗)", "(ト)", "(サ)", "(通)", "(メ)", "(コ)", "(配)", "ノイズ")):
                continue
            for a in match_areas(src_clean):
                data[a]["cards"].append((cur_card, cur_attr, src_clean))

# 4. HPメモリ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "HPメモリ/_index.md")):
    if "場所" not in hdrs:
        continue
    for r in rows:
        if len(r) < 4:
            continue
        for a in match_areas(r[2]):
            data[a]["hp"].append((f"+{norm(r[0])}（{r[1]}）", r[3]))

# 5. ウォーロックの武器
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ウォーロックの武器/_index.md")):
    if "武器名" not in hdrs:
        continue
    for r in rows:
        if len(r) < 7:
            continue
        loc_clean = re.sub(r'<br\s*/?>', ' ', strip_md_links(r[6])).strip()
        if any(k in loc_clean for k in ("初期装備", "あんごう", "イベント")):
            continue
        for a in match_areas(loc_clean):
            stats_s = f"AT:{r[1]} / RA:{r[2]} / CH:{r[3]}"
            data[a]["weapons"].append((r[0], stats_s, loc_clean))

# 6. アビリティ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "アビリティ/_index.md")):
    if "アビリティ名" not in hdrs:
        continue
    cur_ab = ""
    for r in rows:
        if len(r) < 4:
            continue
        if r[0]:
            cur_ab = r[0]
        cost = r[1]
        for loc in re.split(r'<br\s*/?>', r[3]):
            loc_clean = strip_md_links(loc).strip()
            if not loc_clean or any(k in loc_clean for k in ("あんごう", "HELP", "依頼", "初期")):
                continue
            for a in match_areas(loc_clean):
                label = f"{cur_ab}（消費P:{cost}）" if cost else cur_ab
                data[a]["abilities"].append((label, loc_clean))

# 7. ショップ
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "ショップ/_index.md")):
    if sec == "BIGWAVE":
        items = []
        for r in rows[1:]:
            if len(r) >= 2 and r[0]:
                items.append(f"{r[0]}（{r[1]}z）" if r[1] else r[0])
        if items:
            data["BIGWAVE"]["shops"].append(("BIGWAVE（ショップ）", items))
        continue
    shop_cols = []
    for ci, h in enumerate(hdrs):
        if h:
            shop_cols.append((ci - 1, h))
    for col_start, shop_name in shop_cols:
        matched = match_areas(shop_name)
        if not matched:
            continue
        a = matched[0]
        items = []
        for r in rows[1:]:
            if col_start + 1 < len(r) and r[col_start]:
                items.append(f"{r[col_start]}（{r[col_start+1]}z）" if r[col_start+1] else r[col_start])
        if items:
            label = "サブカードショップ" if sec == "サブカードショップ" else "電波商人"
            data[a]["shops"].append((f"{shop_name}（{label}）", items))

# 8. サブイベント
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "サブイベント/_index.md")):
    if "人名" not in hdrs:
        continue
    for r in rows:
        if len(r) >= 4 and r[0]:
            subevents_by_region[sec].append((r[0], re.sub(r'<br\s*/?>', ' ', r[1]), strip_md_links(re.sub(r'<br\s*/?>', ' ', r[2])), re.sub(r'<br\s*/?>', ' ', r[3])))

def classify_node(name):
    if "ノイズウェーブ" in name or "ブラックホール" in name or "メテオサーバー" in name or "ディーラー" in name or "クリムゾン" in name:
        return "hidden"
    if "コスモウェーブ" in name or "オービタル" in name:
        return "sky"
    if "電脳" in name or "ノイズ" in name:
        return "wave"
    return "real"

NODE_STYLES = {
    "real":   {"fill": "#ffffff", "stroke": "#b91c1c", "text": "#0f172a"},
    "wave":   {"fill": "#eff6ff", "stroke": "#2563eb", "text": "#1e3a8a"},
    "sky":    {"fill": "#ecfeff", "stroke": "#0891b2", "text": "#155e75"},
    "hidden": {"fill": "#f5f3ff", "stroke": "#7c3aed", "text": "#4c1d95"},
}

def text_px(s):
    return sum(13.0 if ord(ch) > 127 else 7.6 for ch in s)

def build_region_svg(region):
    tree = region["tree"]
    children = defaultdict(list)
    roots = []
    for name, parent in tree:
        if parent is None:
            roots.append(name)
        else:
            children[parent].append(name)

    node_depth = {}
    node_y = {}
    row_cursor = [0]
    row_h = 36

    def layout(n, depth):
        node_depth[n] = depth
        ch = children[n]
        if not ch:
            node_y[n] = row_cursor[0] * row_h + 22
            row_cursor[0] += 1
        else:
            for c in ch:
                layout(c, depth + 1)
            node_y[n] = (node_y[ch[0]] + node_y[ch[-1]]) / 2.0

    for rt in roots:
        layout(rt, 0)
        row_cursor[0] += 0.35

    max_depth = max(node_depth.values())
    col_w = {}
    for d in range(max_depth + 1):
        names_at_d = [n for n, dp in node_depth.items() if dp == d]
        col_w[d] = max(108, max(int(text_px(n)) + 30 for n in names_at_d))

    col_x = {}
    cur_x = 16
    gap_x = 32
    for d in range(max_depth + 1):
        col_x[d] = cur_x
        cur_x += col_w[d] + gap_x

    svg_w = cur_x - gap_x + 18
    svg_h = max(120, int(row_cursor[0] * row_h) + 22)
    node_h = 27

    parts = [f'<div class="sf-map-wrap">', f'<svg viewBox="0 0 {svg_w} {svg_h}" style="min-width:{min(svg_w, 760)}px" role="group" aria-label="{html.escape(region["title"])}のエリア接続マップ">']
    for name, parent in tree:
        if parent is None:
            continue
        pd, cd = node_depth[parent], node_depth[name]
        x1, y1 = col_x[pd] + col_w[pd], node_y[parent]
        x2, y2 = col_x[cd], node_y[name]
        mx = (x1 + x2) / 2.0
        parts.append(f'<path d="M {x1:.1f} {y1:.1f} C {mx:.1f} {y1:.1f}, {mx:.1f} {y2:.1f}, {x2:.1f} {y2:.1f}" fill="none" stroke="#94a3b8" stroke-width="1.5" />')

    for name, _ in tree:
        d = node_depth[name]
        x, y, w = col_x[d], node_y[name] - node_h / 2.0, col_w[d]
        st = NODE_STYLES[classify_node(name)]
        anc = hugo_anchor(name)
        has_boss = len(data[name]["bosses"]) > 0
        has_shop = len(data[name]["shops"]) > 0
        parts.append(f'<a class="sf-map-node" href="#{html.escape(anc)}">')
        parts.append(f'<rect x="{x}" y="{y:.1f}" width="{w}" height="{node_h}" rx="6" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.5" />')
        parts.append(f'<text x="{x + 10}" y="{node_y[name] + 4.3:.1f}" font-size="12" font-weight="600" fill="{st["text"]}">{html.escape(name)}</text>')
        dot_x = x + w - 8
        if has_boss:
            parts.append(f'<circle cx="{dot_x}" cy="{y + 7:.1f}" r="4" fill="#dc2626"><title>ボス出現</title></circle>')
            dot_x -= 10
        if has_shop:
            parts.append(f'<circle cx="{dot_x}" cy="{y + 7:.1f}" r="4" fill="#d97706"><title>ショップあり</title></circle>')
        parts.append('</a>')

    parts.append('</svg>')
    parts.append(
        '<div class="sf-map-legend">'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#ffffff;border-color:#b91c1c"></span>現実世界</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#eff6ff;border-color:#2563eb"></span>電脳・ノイズ</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#ecfeff;border-color:#0891b2"></span>コスモウェーブ</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#f5f3ff;border-color:#7c3aed"></span>ノイズウェーブ・サーバー</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#dc2626;border-radius:50%"></span>ボス出現</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#d97706;border-radius:50%"></span>ショップあり</span>'
        '</div>'
    )
    parts.append('</div>')
    return "\n".join(parts)

def build_world_svg():
    nodes = [
        ("コダマタウン", 20, 30, 175, "real", "コダマタウン/"),
        ("スピカモール", 20, 82, 175, "real", "スピカモール/"),
        ("オクダマスタジオ", 20, 134, 175, "real", "オクダマスタジオ/"),
        ("シーサーアイランド", 20, 186, 175, "real", "シーサーアイランド/"),
        ("WAXAニホンしぶ", 20, 238, 175, "real", "WAXAニホンしぶ/"),
        ("コスモウェーブ・ノイズウェーブ", 290, 134, 260, "hidden", "コスモウェーブ-ノイズウェーブ/"),
    ]
    pos = {n[0]: (n[1], n[2], n[3]) for n in nodes}
    edges = [
        ("コダマタウン", "コスモウェーブ・ノイズウェーブ"),
        ("オクダマスタジオ", "コスモウェーブ・ノイズウェーブ"),
        ("シーサーアイランド", "コスモウェーブ・ノイズウェーブ"),
        ("WAXAニホンしぶ", "コスモウェーブ・ノイズウェーブ"),
    ]
    h = 34
    parts = ['<div class="sf-map-wrap">', '<svg viewBox="0 0 580 296" role="group" aria-label="流星のロックマン3 ワールド接続マップ">']
    for src, dst in edges:
        x1, y1, w1 = pos[src]
        x2, y2, _ = pos[dst]
        sx, sy = x1 + w1, y1 + h / 2
        ex, ey = x2, y2 + h / 2
        mx = (sx + ex) / 2
        parts.append(f'<path d="M {sx} {sy} C {mx} {sy}, {mx} {ey}, {ex} {ey}" fill="none" stroke="#94a3b8" stroke-width="1.8" />')
    for label, x, y, w, kind, href in nodes:
        st = NODE_STYLES[kind]
        parts.append(f'<a class="sf-map-node" href="{href}">')
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.7" />')
        parts.append(f'<text x="{x + 12}" y="{y + 21.5}" font-size="13" font-weight="700" fill="{st["text"]}">{html.escape(label)}</text>')
        parts.append('</a>')
    parts.append('</svg>')
    parts.append('<div class="sf-map-legend"><span class="sf-map-legend__item">※各地域ボックスをクリックすると、エリア別詳細マップ（ウイルス・ボス・入手アイテム逆引き）へ移動します。</span></div>')
    parts.append('</div>')
    return "\n".join(parts)

for reg in REGIONS:
    rdir = os.path.join(BASE, "マップ", reg["slug"])
    os.makedirs(rdir, exist_ok=True)
    areas = [n for n, _ in reg["tree"]]
    parent_map = {n: p for n, p in reg["tree"]}
    child_map = defaultdict(list)
    for n, p in reg["tree"]:
        if p:
            child_map[p].append(n)
    ext_map = defaultdict(list)
    for src, dst, href in reg["external_links"]:
        ext_map[src].append((dst, href))

    lines = [
        "---",
        f'title: "{reg["title"]}"',
        f'seoTitle: "{reg["seoTitle"]}"',
        f'description: "{reg["desc"]}"',
        'date: 2027-01-01T18:30:00+09:00',
        'lastmod: 2027-01-01T18:30:00+09:00',
        f'slug: "{reg["slug"]}"',
        "draft: false",
        'tableTools: "filter"',
        f'weight: {reg["weight"]}',
        "---",
        f'# {reg["title"]}のマップ攻略',
        "",
        f'『流星のロックマン3』の**{reg["title"]}**エリアの接続図と、サイト内の既存データベース（ウイルス・ボス・ライブラリ・HPメモリ・アビリティ・武器・ショップ等）をエリア別に逆引きした攻略まとめです。',
        "",
        "[← 全マップ一覧へ戻る](docs/マップ)",
        "",
        "## エリア接続図",
        "",
        "各エリア名をクリックすると、このページ内の詳細セクションへ移動します。",
        "",
        build_region_svg(reg),
        "",
        "## エリア別サマリー",
        "",
        "|エリア|出現ボス|主な入手アイテム|ウイルス数|",
        "|---|---|---|---|",
    ]

    for a in areas:
        d = data[a]
        anc = hugo_anchor(a)
        boss_txt = " / ".join(b[0] for b in d["bosses"][:3]) + (" 他" if len(d["bosses"]) > 3 else "") if d["bosses"] else "—"
        item_bits = []
        if d["hp"]:
            item_bits.append(f"HPメモリ×{len(d['hp'])}")
        if d["weapons"]:
            item_bits.append(f"武器×{len(d['weapons'])}")
        if d["abilities"]:
            item_bits.append(f"アビリティ×{len(d['abilities'])}")
        if d["cards"]:
            item_bits.append(f"カード×{len(d['cards'])}")
        if d["shops"]:
            item_bits.append("ショップ")
        item_txt = " / ".join(item_bits) if item_bits else "—"
        v_txt = f"{len(d['viruses'])}種" if d["viruses"] else "—"
        lines.append(f"|[{a}](#{anc})|{boss_txt}|{item_txt}|{v_txt}|")

    lines.extend(["", "## 各エリアの詳細データ", ""])

    for a in areas:
        d = data[a]
        lines.append(f"### {a}")
        badges = []
        if d["bosses"]:
            badges.append('<span class="sf-area-badge sf-area-badge--boss">ボス出現</span>')
        if d["shops"]:
            badges.append('<span class="sf-area-badge sf-area-badge--shop">ショップあり</span>')
        if parent_map[a]:
            badges.append(f'<span class="sf-area-badge">接続元: {html.escape(parent_map[a])}</span>')
        if badges:
            lines.append('<div class="sf-area-badges">' + "".join(badges) + '</div>')
            lines.append("")

        conn_bits = []
        if parent_map[a]:
            p = parent_map[a]
            conn_bits.append(f"接続元: [{p}](#{hugo_anchor(p)})")
        if child_map[a]:
            conn_bits.append("接続先: " + " / ".join(f"[{c}](#{hugo_anchor(c)})" for c in child_map[a]))
        if ext_map[a]:
            conn_bits.append("他地域へ: " + " / ".join(f"[{dst}]({href})" for dst, href in ext_map[a]))
        if conn_bits:
            lines.append("- " + " ｜ ".join(conn_bits))

        has_any = any(d[k] for k in ("bosses", "hp", "weapons", "abilities", "cards", "shops", "viruses"))
        if not has_any:
            lines.append("- ※現時点では接続情報のみ掲載しています（出現ウイルス・ミステリーウェーブ等の情報提供はページ下部フォームから歓迎しています）。")
            lines.append("")
            continue

        if d["bosses"]:
            lines.append("")
            lines.append("**出現ボス**（詳細は [ボスキャラ一覧](docs/ボスキャラ)）")
            for bname, bloc, bdrop in d["bosses"]:
                drop_s = f" — ドロップ: {bdrop}" if bdrop else ""
                lines.append(f"- **{bname}**（{bloc}）{drop_s}")

        items_out = []
        for label, note in d["hp"]:
            items_out.append(f"**HPメモリ {label}**: {note}（[HPメモリ](docs/HPメモリ)）")
        for wname, wstat, wloc in d["weapons"]:
            items_out.append(f"**武器「{wname}」**（{wstat}）: {wloc}（[ウォーロックの武器](docs/ウォーロックの武器)）")
        for ab_label, ab_loc in d["abilities"]:
            items_out.append(f"**アビリティ「{ab_label}」**: {ab_loc}（[アビリティ](docs/アビリティ)）")
        for cname, cattr, csrc in d["cards"]:
            attr_s = f"[{cattr}]" if cattr else ""
            items_out.append(f"**カード「{cname}」**{attr_s}: {csrc}（[ライブラリ](docs/ライブラリ)）")

        if items_out:
            lines.append("")
            lines.append("**入手アイテム・ミステリーウェーブ**")
            for it in items_out:
                lines.append(f"- {it}")

        if d["shops"]:
            lines.append("")
            lines.append("**ショップ品揃え**（詳細は [ショップ一覧](docs/ショップ)）")
            for sname, sitems in d["shops"]:
                lines.append(f"- **{sname}**: " + "、".join(sitems))

        if d["viruses"]:
            lines.append("")
            lines.append("**出現ウイルス**（詳細は [ウイルス一覧](docs/ウイルス)）")
            lines.append("")
            lines.append("|ウイルス名|属性|入手カード|")
            lines.append("|---|---|---|")
            for vname, vattr, vcard, _ in d["viruses"]:
                lines.append(f"|{vname}|{vattr}|{vcard}|")

        lines.append("")

    for sr in reg["subevent_regions"]:
        if subevents_by_region[sr]:
            lines.extend([
                f"## {reg['title']}のサブイベント（HELP依頼）",
                "",
                "詳細は [サブイベント一覧](docs/サブイベント) をご覧ください。",
                "",
                "|人名|解決法|報酬|発生時期|",
                "|---|---|---|---|",
            ])
            for pname, sol, rew, tim in subevents_by_region[sr]:
                lines.append(f"|{pname}|{sol}|{rew}|{tim}|")
            lines.append("")

    lines.append("---")
    lines.append("[← 全マップ一覧へ戻る](docs/マップ)")
    open(os.path.join(rdir, "_index.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"Generated ryusei3 region page: {reg['slug']} ({len(areas)} areas)")

# Update hub page
hub_lines = [
    "---",
    'title: "マップ"',
    'seoTitle: "【流星のロックマン3】マップ・エリア攻略一覧（ノイズウェーブ・ブラックホールサーバー）｜CHIPCOM"',
    'description: "『流星のロックマン3』の全エリアマップ接続図と地域別逆引き攻略まとめ。コダマタウン、スピカモール、オクダマスタジオ、シーサーアイランド、WAXAニホンしぶ、ノイズウェーブ・ブラックホールサーバーを網羅。"',
    "date: 2025-11-30T16:50:22+09:00",
    "lastmod: 2027-01-01T18:30:00+09:00",
    'slug: "マップ"',
    "draft: false",
    "weight: 200",
    "---",
    "# マップ・エリア攻略一覧",
    "",
    "『流星のロックマン3』の全エリア接続構造と、地域別の出現ウイルス・ボス・ミステリーウェーブ・HPメモリ・ショップ逆引き攻略まとめです。",
    "",
    "## ワールド接続図",
    "",
    build_world_svg(),
    "",
    "## 地域別エリア攻略",
    "",
    '<div class="sf-region-grid">',
]

for reg in REGIONS:
    areas = [n for n, _ in reg["tree"]]
    b_cnt = sum(len(data[a]["bosses"]) for a in areas)
    v_cnt = sum(len(data[a]["viruses"]) for a in areas)
    i_cnt = sum(len(data[a]["hp"]) + len(data[a]["cards"]) + len(data[a]["weapons"]) + len(data[a]["abilities"]) for a in areas)
    hub_lines.append(
        f'<a class="sf-region-card" href="{reg["slug"]}/">'
        f'<span class="sf-region-card__title">{html.escape(reg["title"])}</span>'
        f'<span class="sf-region-card__meta">{len(areas)}エリア / ボス{b_cnt}件 / ウイルス{v_cnt}件 / 入手情報{i_cnt}件</span>'
        f'<span class="sf-region-card__desc">{html.escape(reg["summary"])}</span>'
        f'</a>'
    )

hub_lines.append("</div>")
hub_lines.append("")
hub_lines.append("## 全エリア接続ツリー（一覧）")
hub_lines.append("")

for reg in REGIONS:
    hub_lines.append(f'### [{reg["title"]}]({reg["slug"]}/)')
    hub_lines.append("```")
    children = defaultdict(list)
    roots = []
    for n, p in reg["tree"]:
        if p is None:
            roots.append(n)
        else:
            children[p].append(n)
    def dump_tree(node, prefix="", is_last=True, is_root=False):
        if is_root:
            hub_lines.append(f" {node}")
            next_prefix = " "
        else:
            branch = "┗ " if is_last else "┣ "
            hub_lines.append(f"{prefix}{branch}{node}")
            next_prefix = prefix + ("  " if is_last else "┃ ")
        ch = children[node]
        for idx, c in enumerate(ch):
            dump_tree(c, next_prefix, idx == len(ch) - 1, False)
    for rt in roots:
        dump_tree(rt, "", True, True)
    hub_lines.append("```")
    hub_lines.append("")

open(os.path.join(BASE, "マップ/_index.md"), "w", encoding="utf-8").write("\n".join(hub_lines))
print("Updated ryusei3 マップ/_index.md successfully")
