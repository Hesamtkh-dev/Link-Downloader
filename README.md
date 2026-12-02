# 🎬 Simple Link Downloader

**یک دانلودر ساده و سریع برای دانلود ویدیو یا صدا از لینک‌های مختلف، ساخته‌شده با Python و `yt-dlp`.**

> نسخه فارسی در ابتدا قرار دارد و نسخه انگلیسی در ادامه آمده است.

---

# 🇮🇷 فارسی

## 📌 معرفی

**Simple Link Downloader** یک ابزار خط فرمان (CLI) ساده و سبک برای دانلود ویدیو یا فایل صوتی از لینک‌های اینترنتی است.

این پروژه از کتابخانه قدرتمند [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) استفاده می‌کند و بنابراین از تعداد زیادی از پلتفرم‌های محبوب پشتیبانی می‌کند.

از جمله:

- YouTube
- Twitter / X
- TikTok
- Instagram
- Facebook
- Reddit
- و صدها سایت دیگر که توسط `yt-dlp` پشتیبانی می‌شوند.

هدف پروژه این است که دانلود محتوا را تا حد امکان ساده کند:

**لینک را وارد کنید → نوع خروجی را انتخاب کنید → دانلود انجام می‌شود.**

---

## ✨ امکانات

- 🎥 دانلود ویدیو
- 🎵 دانلود فقط صدا
- 🔗 پشتیبانی از لینک‌های مختلف توسط `yt-dlp`
- 📁 ذخیره خودکار فایل‌ها در پوشه `downloads/`
- 🖥️ دارای رابط خط فرمان ساده
- ⚡ بدون نیاز به رابط گرافیکی
- 🐍 نوشته‌شده با Python
- 🎧 خروجی صوتی MP3 با کیفیت 192 kbps
- 📦 امکان اجرای برنامه با لینک به‌صورت مستقیم

---

## 🛠️ پیش‌نیازها

برای اجرای پروژه به موارد زیر نیاز دارید:

- Python 3
- `yt-dlp`
- `FFmpeg` — برای استخراج صدا و همچنین ادغام ویدیو و صدا در برخی دانلودها

---

## 📥 نصب

ابتدا مطمئن شوید Python روی سیستم شما نصب است.

سپس `yt-dlp` را نصب کنید:

```bash
pip install yt-dlp
```

برای بررسی نصب:

```bash
yt-dlp --version
```

### نصب FFmpeg

برای قابلیت‌های صوتی و پردازش بعضی از فایل‌های ویدیویی، نصب FFmpeg توصیه می‌شود.

پس از نصب، مطمئن شوید دستور زیر در ترمینال قابل اجرا است:

```bash
ffmpeg -version
```

---

## 🚀 اجرا

### حالت تعاملی

ساده‌ترین روش اجرای برنامه:

```bash
python3 downloader.py
```

سپس برنامه از شما لینک را دریافت می‌کند:

```text
Paste the link here:
```

بعد از وارد کردن لینک، نوع دانلود را انتخاب کنید:

```text
Download as (v)ideo or (a)udio only? [v/a]:
```

---

## 🔗 دانلود مستقیم با لینک

همچنین می‌توانید لینک را مستقیماً هنگام اجرای برنامه وارد کنید:

```bash
python3 downloader.py "https://example.com/video-link"
```

---

## 🎵 دانلود فقط صدا

برای دانلود فقط فایل صوتی:

```bash
python3 downloader.py "https://example.com/video-link" --audio
```

خروجی صوتی به صورت MP3 و با کیفیت **192 kbps** ذخیره می‌شود.

---

## 📂 محل ذخیره فایل‌ها

تمام فایل‌های دانلودشده در پوشه زیر قرار می‌گیرند:

```text
downloads/
```

ساختار پروژه پس از اولین دانلود می‌تواند به شکل زیر باشد:

```text
.
├── downloader.py
├── downloads/
│   ├── Example Video.mp4
│   └── Example Song.mp3
└── README.md
```

نام فایل‌ها بر اساس عنوان محتوای دانلودشده تعیین می‌شود.

---

## 🎥 حالت Video

در حالت ویدیو، برنامه تلاش می‌کند بهترین ویدیو و بهترین صدای موجود را دریافت کرده و در صورت نیاز آن‌ها را با هم ترکیب کند.

خروجی نهایی در حالت معمول با فرمت:

```text
.mp4
```

ذخیره می‌شود.

---

## 🎧 حالت Audio

با استفاده از:

```bash
--audio
```

برنامه به‌جای دانلود ویدیو، بهترین فایل صوتی موجود را دریافت کرده و آن را به:

```text
MP3
```

تبدیل می‌کند.

کیفیت پیش‌فرض:

```text
192 kbps
```

---

## 🧩 نحوه عملکرد

روند کلی برنامه به این صورت است:

```text
User
  │
  ▼
Enter URL
  │
  ▼
Select Video / Audio
  │
  ▼
yt-dlp
  │
  ├── Video ──► Best Video + Best Audio ──► MP4
  │
  └── Audio ──► Best Audio ──► MP3
  │
  ▼
downloads/
```

---

## 🛠️ خطاهای رایج

### `yt-dlp is not installed`

اگر این خطا را مشاهده کردید:

```text
yt-dlp is not installed.
```

دستور زیر را اجرا کنید:

```bash
pip install yt-dlp
```

---

### `ffmpeg is not installed`

اگر استخراج صدا یا ادغام فایل‌های ویدیویی با مشکل مواجه شد، نصب بودن FFmpeg را بررسی کنید:

```bash
ffmpeg -version
```

---

### لینک کار نمی‌کند

ممکن است:

- سایت موردنظر توسط `yt-dlp` پشتیبانی نشود.
- لینک خصوصی باشد.
- محتوا نیاز به احراز هویت داشته باشد.
- ویدیو حذف یا محدود شده باشد.
- سایت تغییراتی ایجاد کرده باشد که نیازمند نسخه جدید `yt-dlp` باشد.

در این شرایط ابتدا `yt-dlp` را به‌روزرسانی کنید:

```bash
pip install -U yt-dlp
```

---

## 🔐 حریم خصوصی

این برنامه به‌صورت پیش‌فرض هیچ سرویس ابری یا سرور اختصاصی برای انتقال فایل‌های شما ندارد.

دانلود مستقیماً روی سیستم شما انجام می‌شود و فایل‌ها در پوشه:

```text
downloads/
```

ذخیره می‌شوند.

---

## ⚠️ نکات قانونی

این ابزار صرفاً یک ابزار فنی برای دانلود محتوای آنلاین است.

مسئولیت استفاده از آن بر عهده کاربر است. هنگام دانلود محتوا، قوانین کشور محل استفاده، قوانین پلتفرم مربوطه و حقوق مالکیت معنوی صاحب محتوا را رعایت کنید.

از دانلود یا بازنشر محتوایی که اجازه قانونی آن را ندارید خودداری کنید.

---

---

# 🇬🇧 English

## 📌 Overview

**Simple Link Downloader** is a lightweight command-line tool for downloading video or audio from online URLs.

The project is powered by [`yt-dlp`](https://github.com/yt-dlp/yt-dlp), allowing it to work with a large number of supported websites and platforms.

Examples include:

- YouTube
- Twitter / X
- TikTok
- Instagram
- Facebook
- Reddit
- And hundreds of other websites supported by `yt-dlp`

The goal is simple:

**Paste a URL → choose Video or Audio → download the content.**

---

## ✨ Features

- 🎥 Video downloading
- 🎵 Audio-only downloading
- 🔗 Support for many websites through `yt-dlp`
- 📁 Automatic `downloads/` directory creation
- 🖥️ Simple command-line interface
- ⚡ Lightweight and easy to use
- 🐍 Written in Python
- 🎧 MP3 audio extraction at 192 kbps
- 📦 Supports both interactive and direct URL usage

---

## 🛠️ Requirements

You need:

- Python 3
- `yt-dlp`
- `FFmpeg` — recommended for audio extraction and media merging

---

## 📥 Installation

Make sure Python 3 is installed on your system.

Then install `yt-dlp`:

```bash
pip install yt-dlp
```

Verify the installation:

```bash
yt-dlp --version
```

### Install FFmpeg

FFmpeg is recommended for audio extraction and for processing/merging some video streams.

Verify that it is available:

```bash
ffmpeg -version
```

---

## 🚀 Usage

### Interactive Mode

Run:

```bash
python3 downloader.py
```

The program will ask for a URL:

```text
Paste the link here:
```

Then choose the desired output:

```text
Download as (v)ideo or (a)udio only? [v/a]:
```

---

## 🔗 Download Directly From a URL

You can also provide the URL directly:

```bash
python3 downloader.py "https://example.com/video-link"
```

---

## 🎵 Download Audio Only

To download audio instead of video:

```bash
python3 downloader.py "https://example.com/video-link" --audio
```

The resulting audio is converted to:

```text
MP3
```

with a default quality of:

```text
192 kbps
```

---

## 📂 Output Directory

Downloaded files are automatically stored inside:

```text
downloads/
```

After downloading some files, the project may look like:

```text
.
├── downloader.py
├── downloads/
│   ├── Example Video.mp4
│   └── Example Song.mp3
└── README.md
```

File names are generated from the title of the downloaded content.

---

## 🎥 Video Mode

In video mode, the program attempts to download the best available video and audio streams.

When separate video and audio streams are provided, they are merged into a final:

```text
.mp4
```

file.

---

## 🎧 Audio Mode

When the `--audio` option is used, the program downloads the best available audio stream and processes it into:

```text
MP3
```

The default audio quality is:

```text
192 kbps
```

---

## 🧩 How It Works

The basic workflow is:

```text
User
  │
  ▼
Enter URL
  │
  ▼
Select Video / Audio
  │
  ▼
yt-dlp
  │
  ├── Video ──► Best Video + Best Audio ──► MP4
  │
  └── Audio ──► Best Audio ──► MP3
  │
  ▼
downloads/
```

---

## 🛠️ Troubleshooting

### `yt-dlp is not installed`

If you see:

```text
yt-dlp is not installed.
```

install it with:

```bash
pip install yt-dlp
```

---

### FFmpeg-related Errors

If audio extraction or video/audio merging fails, verify that FFmpeg is installed:

```bash
ffmpeg -version
```

---

### The URL Does Not Work

Possible causes include:

- The website is not supported by `yt-dlp`.
- The URL points to private content.
- Authentication is required.
- The content has been removed.
- The website changed its implementation.
- Your `yt-dlp` version is outdated.

Try updating `yt-dlp`:

```bash
pip install -U yt-dlp
```

---

## 🔐 Privacy

The program does not require a dedicated cloud server to process your downloads.

Downloads are performed on your local machine and saved inside:

```text
downloads/
```

---

## ⚠️ Legal Notice

This project is a technical tool for downloading online content.

Users are responsible for how they use it. Always respect applicable laws, the terms of service of the relevant platform, and the copyright or intellectual-property rights of content owners.

Do not download or redistribute content that you do not have permission to use.

---
---

## ⭐ Credits

Built with:

- **Python**
- **yt-dlp**
- **FFmpeg**

Special thanks to the developers and contributors of `yt-dlp` and FFmpeg.
