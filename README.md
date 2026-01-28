# 📝 Flet To-Do List App

A modern, feature-rich To-Do List application built with Python and Flet. Manage your tasks efficiently with priorities, reminders, and an intuitive user interface.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flet](https://img.shields.io/badge/Flet-0.80.4+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 📋 Task Management
- ✅ **Add Tasks** - Quick task creation with text input
- ✅ **Mark as Done** - Check off completed tasks with strikethrough styling
- ✅ **Delete Tasks** - Remove tasks with a single tap
- ✅ **Persistent Storage** - Tasks saved automatically to JSON file

### 🎯 Priority System
- 🔴 **High Priority** - Red indicator with double arrow up icon
- 🟠 **Medium Priority** - Orange indicator with arrow up icon
- 🟢 **Low Priority** - Green indicator with arrow down icon
- 🔄 **Quick Toggle** - Tap priority icon to cycle through levels

### ⏰ Smart Reminders
- 🔔 **Set Reminders** - Schedule notifications for specific times (HH:MM format)
- 📱 **Visual Alerts** - Large, prominent dialog when reminder time is reached
- ⏱️ **Snooze Function** - Postpone reminders by 5 minutes
- ✓ **Quick Actions** - Mark as done or dismiss directly from alert

### 🔍 Search & Filter
- 🔎 **Real-time Search** - Filter tasks as you type
- 🧹 **Clear Search** - Reset filters with one click
- 👁️ **Show/Hide** - Tasks automatically filtered based on search query

### 🔔 Notification System
- 📊 **Badge Counter** - Shows number of unread notifications
- 🔵 **Read/Unread Tracking** - Visual indicators for notification status
- 📋 **Notification Panel** - View all upcoming reminders in one place
- 🗑️ **Clear All** - Remove all reminders at once
- ➡️ **Navigate to Task** - Click notification to jump to specific task

### 🎨 User Interface
- 🌟 **Beautiful Splash Screen** - Animated logo on app startup
- 📊 **Task Statistics** - Real-time count of total, done, and pending tasks
- 🎨 **Color-Coded** - Priority-based visual indicators
- 📱 **Mobile-Friendly** - Optimized for touch interactions
- 🌈 **Modern Design** - Clean, professional appearance

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip or uv package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/asiifkarim/Flet-To-do-list-app.git
   cd Flet-To-do-list-app
   ```

2. **Install dependencies**

   Using pip:
   ```bash
   pip install -r requirements.txt
   ```

   Using uv (recommended):
   ```bash
   uv sync
   ```

3. **Run the application**

   Using pip:
   ```bash
   python src/main.py
   ```

   Using uv:
   ```bash
   uv run flet run
   ```

## 📱 Building for Mobile

### Android APK

Build the app as an Android APK:

```bash
flet build apk -v
```

The APK will be created in the `build/apk` directory.

For more details on Android packaging, see the [Flet Android Guide](https://docs.flet.dev/publish/android/).

### iOS IPA

Build the app for iOS:

```bash
flet build ipa -v
```

For more details on iOS packaging, see the [Flet iOS Guide](https://docs.flet.dev/publish/ios/).

## 🌐 Running as Web App

Run the app in web browser mode:

```bash
uv run flet run --web
```

Or specify a custom port:

```bash
uv run flet run --web --port 8550
```

## 📖 Usage Guide

### Adding a Task
1. Type your task in the input field
2. Select priority level (Low/Medium/High)
3. Click the **+** button or press Enter

### Setting a Reminder
1. Click the **alarm icon** (🔔) on any task
2. Enter time in 24-hour format (e.g., 14:30)
3. Click **Save**

### Managing Notifications
1. Click the **notification bell** in the header
2. View all upcoming reminders
3. Click **arrow (→)** to navigate to a task
4. Click **Clear All** to remove all reminders

### Changing Priority
1. Click the **priority icon** on any task
2. Priority cycles: Low → Medium → High → Low

### Searching Tasks
1. Type in the search bar at the top
2. Tasks filter in real-time
3. Click **X** to clear search

## 🗂️ Project Structure

```
Flet-To-do-list-app/
├── src/
│   ├── main.py              # Main application code
│   └── assets/              # App icons and images
│       ├── icon.png
│       └── splash_android.png
├── pyproject.toml           # Project configuration
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
├── README.md               # This file
└── tasks.json              # Task storage (auto-generated)
```

## 🔧 Configuration

### Android Permissions

The app requests the following Android permissions (configured in `pyproject.toml`):
- `POST_NOTIFICATIONS` - Show notifications
- `SCHEDULE_EXACT_ALARM` - Schedule reminders
- `USE_EXACT_ALARM` - Use exact alarm timing
- `WAKE_LOCK` - Keep device awake for notifications
- `RECEIVE_BOOT_COMPLETED` - Restart reminders after reboot

### App Metadata

Edit `pyproject.toml` to customize:
- App name and version
- Organization details
- Copyright information

## 💾 Data Storage

Tasks are stored in `tasks.json` in the app directory. The file includes:
- Task text
- Completion status
- Priority level
- Reminder time
- Notification read status

**Backup your tasks:** Copy `tasks.json` to save your data.

## ⚠️ Known Limitations

### Background Notifications
- ⚠️ Notifications only work when the app is **open**
- ⚠️ No background service support (Flet limitation)
- ⚠️ No sound or vibration alerts
- ℹ️ For true background notifications, consider rebuilding with Flutter or React Native

### Platform Support
- ✅ Desktop (Windows, macOS, Linux)
- ✅ Web browsers
- ✅ Android (with limitations)
- ✅ iOS (with limitations)

## 🛠️ Development

### Running in Development Mode

```bash
uv run flet run --verbose
```

### Building for Desktop

**Windows:**
```bash
flet build windows -v
```

**macOS:**
```bash
flet build macos -v
```

**Linux:**
```bash
flet build linux -v
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Asif Karim**
- GitHub: [@asiifkarim](https://github.com/asiifkarim)

## 🙏 Acknowledgments

- Built with [Flet](https://flet.dev/) - Python framework for building multi-platform apps
- Icons from [Material Design Icons](https://fonts.google.com/icons)

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/asiifkarim/Flet-To-do-list-app/issues) page
2. Create a new issue with detailed description
3. Include screenshots if applicable

## 🔮 Future Enhancements

- [ ] Cloud sync (Firebase/Supabase)
- [ ] Task categories/tags
- [ ] Recurring tasks
- [ ] Task notes/descriptions
- [ ] Dark mode theme
- [ ] Export/Import tasks
- [ ] Task sharing
- [ ] Voice input
- [ ] Subtasks support
- [ ] Calendar view

---

⭐ **Star this repo** if you find it helpful!

Made with ❤️ using Python and Flet
