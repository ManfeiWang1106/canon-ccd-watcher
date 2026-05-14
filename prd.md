# Canon CCD Camera Watcher

## Goal

自动监控日本二手网站上的佳能CCD相机价格。

当发现价格低于10000日元时，
自动发送邮件通知我。

---

## Target Websites

- Mercari
- Yahoo Auctions
- Yahoo Furima

---

## Keywords

- Canon IXY
- Canon PowerShot
- Canon Digital IXUS

---

## Conditions

- Price < 10000 JPY
- Only notify new items
- Avoid duplicate notifications

---

## Features

1. Search websites periodically
2. Extract title / price / URL
3. Filter target items
4. Save notified history
5. Send email notification

---

## Tech Stack

- Python
- requests
- BeautifulSoup
- Gmail SMTP

---

## Future Ideas

- LINE notification
- Discord notification
- Image recognition
- AI judging whether item is "good deal"