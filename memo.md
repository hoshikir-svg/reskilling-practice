
関数1  名前: filter_by_date  受け取るもの: events, target_date  返すもの: 開始時刻順イベントリスト  役割: フィルタリング
関数2  名前: print  受け取るもの: str  返すもの: ターミナルテキスト  役割: フィードバックやプロンプト表示
関数3  名前: len  受け取るもの: obj  返すもの: 文字数INT  役割: 文字数カウント


関数1 
load_schedule
ファイル名予定のリスト
JSONを読み込む。無ければ理由を出して⽌まる

関数2
pick_by_date
予定のリストと⽇付
その⽇の予定だけを、時刻順に並べたリスト
⽇付で絞る

関数3
format_event
予定1件（辞書）
09:00-18:00 研修 @オンラインの形の⽂字列
1件を1⾏の⽂字列にする


## 第3回 午前
1ページ開いたときの往復の数（およそ）: 534Req 回
curl -I の1行目: HTTP/2 200
無いページの1行目: HTTP/2 404
API の full_name: "hoshikir-svg/reskilling-practice"
pushed_at: 2026-12-09T01:31:49Z