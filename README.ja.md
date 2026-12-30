<div align="center">
  <img src="static/logo-mochi.png" alt="Miko" width="92" />
  <h1>Miko</h1>
  <p><strong>常時稼働・待ち時間ゼロのパーソナル万能 AI エージェント —— 複数マシン上のネイティブ AI CLI を統合オーケストレーション</strong></p>
  <p>
    <a href="README.md">English</a> ·
    <a href="README.zh-CN.md">简体中文</a> ·
    <strong>日本語</strong> ·
    <a href="README.ko.md">한국어</a> ·
    <a href="worker/README.md">Worker ガイド</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.9+-3776ab?logo=python&logoColor=white" alt="Python 3.9+" />
    <img src="https://img.shields.io/badge/License-MIT-22c55e" alt="MIT License" />
    <img src="https://img.shields.io/badge/UI_言語-8言語対応_(EN|ZH|JA|KO|FR|PT|ES|DE)-6366f1" alt="8 UI Languages" />
    <img src="https://img.shields.io/badge/Local--First-SQLite%20%2B%20ゼロテレメトリ-0ea5e9" alt="Local First" />
  </p>
</div>

---

## コア設計：全二重デュアルループ・アーキテクチャ

従来の AI コーディングツールは、エージェントが処理を終えるまで入力欄がロックされ**待ち時間が発生**します。**Miko は「即時対話（System-1）」と「非同期並列実行（System-2）」を完全分離した全二重デュアルループ構造により、思考を一切止めずに作業を進められます。**

<p align="center">
  <img src="docs/assets/miko-dual-loop-architecture.svg" alt="Miko Full-Duplex Dual-Loop Architecture" width="100%" />
</p>

### リアルタイム対話と 5 系統インテントルーティング

1. **Loop 1 — System-1 高速フロントデスク（初回トークン `< 1 秒`・ツール呼び出しゼロ）**
   - 実行中ジョブ・直近完了サマリー・ピン留めセッション・オンライン Worker CLI・共有メモリ Wiki 索引をまとめた `<dot_world_state>` をメモリ上で約 2ms で取得。
   - 重いツールを一切呼ばず即座に自然な返答をストリーミング出力（`送信済み → 既読 → 入力中 → ストリーム` の滑らかな IM リズム）し、入力欄は**常にノンブロッキング**のまま追質問や割り込みが可能です。
2. **決定論的 5 系統インテントルーター（`<dot_action>`）**
   - **`direct_reply`** — 雑談・知識 Q&A・進捗確認などは Loop 1 内で即座に完結。
   - **`spawn_bg_job`** — 天気・予定確認など軽量な読み取り専用クエリを裏ジョブへ委譲し、完了時に要約カードをメインチャットへ自動返却。
   - **`dispatch_session`** — 実装・デバッグ・コードレビュー・深掘り調査では独立セッションと **自動 Git Worktree**・統合 TODO を作成し、**ユーザーの元入力と画像を書き換えずにそのまま転送**。
   - **`continue_session`** — 既存／ピン留め済みセッションの履歴・作業ディレクトリ・Worktree を維持したまま作業を継続。
   - **`steer / cancel`** — 実行中ジョブへの途中方針修正や即時キャンセル。
3. **Loop 2 — System-2 非同期並列実行基盤 ＆ リアルタイム帰還バス**
   - **LocalWorker** とリモート **Worker ノード**（`pa_worker.py`）にまたがり最大 24 並列で公式 CLI ターンを実行。
   - 完了結果は WebSocket + SQLite WAL 帰還バス経由でチャットへ自動通知され、画面下部の **タスク受信箱**（マルチデバイス間で既読／未読をリアルタイム同期）と System-1 の世界状態を即時更新します。

---

## 主な特徴

- **待ち時間ゼロの即時対話** — いつでも話しかけられ、入力欄がブロックされることはありません。裏で自動的に並列処理・進捗追跡・結果集約を行います。
- **ネイティブ Harness 最適性の信念：独自 Harness 不使用・無注入・CLI 直接接続** — 最先端モデルは公式に共訓練されたネイティブ Harness 上でこそ最大性能を発揮するという設計思想に基づき、Miko は**独自のラッパー Harness を作らず、侵入的なプロンプトやツール注入も行いません**。**Claude Code**、**OpenAI Codex**、**Antigravity / Gemini** およびカスタムプロキシをそのまま CLI レイヤーで直接駆動し、ネイティブツール群・推論品質・MCP・Hooks・Skills・権限モデルおよび**ターミナルとの双方向履歴同期**を 100% 保持します。
- **シンプルで洗練された UI と滑らかな 60fps アニメーション** — 迷わず素早く使えるミニマル設計（ワンクリック集中モードのサイドバー折りたたみ、邪魔にならない受信箱、スマホ左端スワイプジェスチャー、ダーク／ライト／クリームの 3 テーマ）と、60fps の繊細なマイクロアニメーション（滑らかなストリーム表示、既読アニメーション、アンカー固定でガタつかない履歴スクロール）をデスクトップ・モバイルの両方で実現。
- **8 言語の UI に標準対応** — **English / 简体中文 / 日本語 / 한국어 / Français / Português / Español / Deutsch** の **8 言語**をサイドバーや設定からリロードなしで即時切替可能。
- **プロアクティブ・レーダー** — arXiv 論文・GitHub リポジトリ・Hacker News・未解決トピックを定期巡回し、本文やソースを読み込んだ上で要点を 3 行に要約して自動プッシュ。
- **オールラウンドなパーソナルエージェント** — コーディング、自動 Git Worktree 分離、行単位 Diff レビュー、GitHub/GitLab/Linear/Jira イシュー連携、統合 TODO、マルチマシン連携（MacBook + Linux + GPU サーバー）、スマホ PWA を 1 つに統合。
- **CLI 横断の長期共有メモリ（Compiled Wiki）** — `SessionStart` Hook と定期キュレーターにより好みや設計判断を Markdown Wiki に自動蓄積し、CLI を切り替えても文脈が途切れません。
- **ローカルファースト ＆ プライバシー重視** — 自分のマシンやプライベートサーバーで完結。SQLite WAL、PBKDF2 + `HttpOnly` 認証、アウトバウンド専用 Worker WebSocket（コマンド許可リスト＋監査ログ付き）、ゼロテレメトリ。

---

## Miko と Orca の比較

[Orca](https://github.com/stablyai/orca) は並列 Git Worktree 開発に特化した優れたデスクトップ ADE です。**Miko は「コーディング専用 IDE」から「24 時間稼働のパーソナル総合ハブ」へと進化しています：**

| 比較項目 | **Miko** | **Orca (`stablyai/orca`)** |
| :--- | :--- | :--- |
| **立ち位置** | **24×7 パーソナル万能エージェント**（即時対話・開発・調査・レーダー・統合 TODO・複数端末自動化） | **コーディング特化型デスクトップ ADE** |
| **対話モデル** | **全二重デュアルループ**：常時即時応答＋ 5 系統ルーティング＋受信箱＆ワンクリックセッション昇格 | Worktree 単位のターン制ターミナル操作 |
| **UI ＆ マルチデバイス** | **軽量 Python Hub 単体**で 60fps Web/PWA（**8 言語対応**）を配信＋依存ゼロの `pa_worker.py` | 重厚な Electron デスクトップアプリ中心 |
| **能動インテリジェンス** | **内蔵レーダー**が論文・OSS を自動精読し能動的に報告 | 手動プロンプト起点が中心 |
| **CLI 横断メモリ** | **統合 Compiled Wiki** を全 CLI 間で自動共有 | Worktree／セッション単位で分離 |
| **ネイティブ履歴同期** | ローカル・リモート端末の CLI 履歴と**リアルタイム双方向同期** | アプリ内管理セッション中心 |
| **Worktree ＆ Diff** | 自動 Git Worktree 分離・コードツリー・行単位 Diff レビュー・イシュー連携を内蔵 | Git Worktree 分離・Diff コメントを内蔵 |

---

## クイックスタート

### 方法 1：AI エージェントに丸投げして自動セットアップ（推奨）

**Claude Code**、**Codex**、**Antigravity** をお使いなら、以下の 1 行をターミナルで実行するだけです（先頭の `claude` は `codex` や `agy` に置き換え可能）。環境構築・起動・エラー修正・疎通確認まで自動で完了します：

```bash
claude "https://github.com/zhang954527/Miko.git を ~/Miko にクローンし、Python 3.10+ の仮想環境 (.venv) を作成して requirements.txt をインストールしてください。このマシンで利用可能な CLI（claude、codex、agy 等）を確認した上で、Miko Hub をバックグラウンド起動（デフォルト 127.0.0.1:14500、使用中なら空きポートを選択し、必要なら systemd/LaunchAgent も設定）し、HTTP 200 を確認してください。エラーが出た場合は自動修正し、使える状態になったらアクセス URL と検出した CLI 一覧を教えてください。"
```

Cursor や Windsurf などの AI エディタにそのまま貼り付ける場合はこちら：

```text
Miko（https://github.com/zhang954527/Miko.git）をこのマシンにインストールして、ブラウザですぐ使える状態までデプロイしてください：
1. ~/Miko にリポジトリをクローン（既存なら更新）。
2. Python 3.10+ の仮想環境（.venv）を作成し requirements.txt をインストール。
3. 導入済みのコーディング CLI（claude / codex / agy など）を検出して報告。
4. Miko Hub を 127.0.0.1:14500 でバックグラウンド起動し HTTP 200 を検証。
5. 依存関係や環境のエラーがあれば自動で解決し、最後にブラウザで開く URL を案内してください。
```

### 方法 2：手動でインストール＆起動

```bash
git clone https://github.com/zhang954527/Miko.git
cd Miko
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Miko Hub を起動（デフォルト: http://127.0.0.1:14500）
python3 server.py
```

ブラウザで `http://127.0.0.1:14500` を開くと初回セットアップ画面が表示され、パスフレーズを設定するだけですぐに使い始められます。リモートマシン（MacBook / GPU サーバー等）の接続方法は [worker/README.md](worker/README.md) をご覧ください。

---

## ライセンス

[MIT](LICENSE)
