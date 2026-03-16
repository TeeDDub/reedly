# Reedly

A terminal CLI for [Feedly](https://feedly.com) RSS reader. Read, search, and manage your feeds without leaving the terminal.

> [한국어](#한국어) below.

## Installation

```bash
# Install with uv
uv tool install reedly

# Or install with pip
pip install reedly
```

## Setup

Get your Feedly Developer Access Token from your [Feedly account](https://feedly.com/v3/auth/dev), then:

```bash
reedly login
```

Verify with:

```bash
reedly whoami
```

## Usage

### Subscriptions

```bash
# List all subscriptions
reedly subscriptions list

# Subscribe to a feed
reedly subscriptions add https://example.com/feed
reedly subscriptions add https://example.com/feed -c Tech -t "My Feed"

# Unsubscribe
reedly subscriptions remove "feed/https://example.com/feed"
```

### Reading Articles

```bash
# Read from a stream (feed, category, or tag)
reedly read <stream_id>
reedly read <stream_id> --count 5 --unread-only
reedly read <stream_id> --full  # render full article content

# Get a specific entry
reedly entries get <entry_id>
reedly entries mget <id1> <id2>
```

### Search

```bash
# Search for feeds
reedly search feeds "tech"
reedly search feeds "python" --locale en

# Search articles
reedly search articles "machine learning"
reedly search articles "rust" --stream-id <stream_id>
```

### Categories & Tags

```bash
reedly categories list
reedly categories delete <category_id>

reedly tags list
reedly tags tag <tag_id> <entry_id>
reedly tags untag <tag_id> <entry_id>
```

### Unread & Markers

```bash
# Show unread counts
reedly unread

# Mark as read
reedly mark-read entries <entry_id1> <entry_id2>
reedly mark-read feeds <feed_id>
reedly mark-read categories <category_id>
```

### OPML

```bash
# Export subscriptions
reedly opml export -o my-feeds.opml

# Import subscriptions
reedly opml import my-feeds.opml
```

### Feed Info

```bash
reedly feeds info "feed/https://example.com/feed"
```

## All Commands

| Command | Description |
|---|---|
| `reedly login` | Save Developer Access Token |
| `reedly logout` | Remove stored token |
| `reedly whoami` | Show user profile |
| `reedly subscriptions list\|add\|remove` | Manage subscriptions |
| `reedly feeds info` | Show feed details |
| `reedly read` | Read articles from a stream |
| `reedly entries get\|mget` | Get entries by ID |
| `reedly categories list\|delete` | Manage categories |
| `reedly tags list\|tag\|untag` | Manage tags/boards |
| `reedly unread` | Show unread counts |
| `reedly mark-read` | Mark as read |
| `reedly search feeds\|articles` | Search |
| `reedly opml export\|import` | OPML import/export |

## Requirements

- Python 3.12+
- Feedly account with Developer Access Token

## License

MIT

---

# 한국어

터미널에서 [Feedly](https://feedly.com) RSS 리더를 사용할 수 있는 CLI 도구입니다. 터미널을 벗어나지 않고 피드를 읽고, 검색하고, 관리할 수 있습니다.

## 설치

```bash
# uv로 설치
uv tool install reedly

# 또는 pip으로 설치
pip install reedly
```

## 설정

[Feedly 계정](https://feedly.com/v3/auth/dev)에서 Developer Access Token을 발급받은 후:

```bash
reedly login
```

인증 확인:

```bash
reedly whoami
```

## 사용법

### 구독 관리

```bash
# 구독 목록 조회
reedly subscriptions list

# 피드 구독
reedly subscriptions add https://example.com/feed
reedly subscriptions add https://example.com/feed -c Tech -t "내 피드"

# 구독 해제
reedly subscriptions remove "feed/https://example.com/feed"
```

### 기사 읽기

```bash
# 스트림에서 기사 읽기 (피드, 카테고리, 태그)
reedly read <stream_id>
reedly read <stream_id> --count 5 --unread-only
reedly read <stream_id> --full  # 전체 기사 내용 렌더링

# 특정 기사 조회
reedly entries get <entry_id>
reedly entries mget <id1> <id2>
```

### 검색

```bash
# 피드 검색
reedly search feeds "tech"
reedly search feeds "python" --locale ko

# 기사 검색
reedly search articles "머신러닝"
reedly search articles "rust" --stream-id <stream_id>
```

### 카테고리 & 태그

```bash
reedly categories list
reedly categories delete <category_id>

reedly tags list
reedly tags tag <tag_id> <entry_id>
reedly tags untag <tag_id> <entry_id>
```

### 읽음 상태

```bash
# 미읽은 기사 수 조회
reedly unread

# 읽음 처리
reedly mark-read entries <entry_id1> <entry_id2>
reedly mark-read feeds <feed_id>
reedly mark-read categories <category_id>
```

### OPML

```bash
# 구독 내보내기
reedly opml export -o my-feeds.opml

# 구독 가져오기
reedly opml import my-feeds.opml
```

## 요구 사항

- Python 3.12+
- Feedly Developer Access Token
