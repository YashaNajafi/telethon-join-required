# Telethon Join Required

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge)
![Telethon](https://img.shields.io/badge/Telethon-Latest-2CA5E0?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Async](https://img.shields.io/badge/Async-Await-orange?style=for-the-badge)

A lightweight, reusable decorator for **Telethon** that enforces mandatory Telegram channel membership before allowing a handler to execute.

Simply provide a list of required channel IDs, and the decorator will automatically verify the user's membership.

---

## ✨ Features

- 🚀 Simple decorator-based API
- 📢 Supports multiple required channels
- ⚡ Fully asynchronous
- 🧩 Lightweight and reusable
- 🗄️ No database required
- 🔌 No framework dependencies
- 🛡️ Dedicated exceptions
- 📦 Easy integration into any Telethon project

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/telethon-join-required.git
```

Or simply copy the module into your project.

Install Telethon:

```bash
pip install telethon
```

---

## 🚀 Usage

```python
from telethon import events
from join_required import join_required

REQUIRED_CHANNELS = [
    -1001234567890,
    -1009876543210,
]

@app.on(events.NewMessage(pattern="/start"))
@join_required(REQUIRED_CHANNELS)
async def start(event):
    await event.reply("Welcome!")
```

---

## ⚠️ Handling Exceptions

```python
from join_required import (
    UserNotJoinedError,
    BotNotAdminError,
)

try:
    ...
except UserNotJoinedError as e:
    print(e.channels)

except BotNotAdminError:
    print("Bot must be administrator in all required channels.")
```

---

## 📚 Exceptions

### `UserNotJoinedError`

Raised when the user has not joined one or more required channels.

```python
except UserNotJoinedError as e:
    print(e.channels)
```

---

### `BotNotAdminError`

Raised when the bot is not an administrator in one of the required channels.

```python
except BotNotAdminError:
    ...
```

---

## 📋 Requirements

- Python 3.10+
- Telethon

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

If you have an idea or find a bug, feel free to open an issue or submit a pull request.

---

## 📄 License

This project is licensed under the **MIT License**.
