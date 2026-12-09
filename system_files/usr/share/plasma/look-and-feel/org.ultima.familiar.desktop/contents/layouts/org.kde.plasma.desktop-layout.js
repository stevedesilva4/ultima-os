// Ultima Familiar: one taskbar at the bottom, laid out like Windows.

var taskbar = new Panel
taskbar.location = "bottom"
taskbar.height = 2 * Math.ceil(gridUnit * 2.5 / 2)
taskbar.floating = false

// Start menu on the left
var start = taskbar.addWidget("org.kde.plasma.kickoff")
start.currentConfigGroup = ["General"]
start.writeConfig("icon", "ultima-start")

// Pinned and running apps
taskbar.addWidget("org.ultima.assistant")
var tasks = taskbar.addWidget("org.kde.plasma.icontasks")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", [
    "applications:org.kde.dolphin.desktop",
    "applications:com.google.Chrome.desktop",
    "applications:com.visualstudio.code.desktop",
    "applications:org.libreoffice.LibreOffice.desktop",
    "applications:com.usebottles.bottles.desktop",
    "applications:org.kde.discover.desktop"
])
taskbar.addWidget("org.kde.plasma.marginsseparator")

// Status icons, clock and "show desktop" on the right
taskbar.addWidget("org.kde.plasma.systemtray")
var clock = taskbar.addWidget("org.kde.plasma.digitalclock")
clock.currentConfigGroup = ["Appearance"]
clock.writeConfig("showDate", "true")
clock.writeConfig("dateDisplayFormat", "BelowTime")
taskbar.addWidget("org.kde.plasma.showdesktop")

var desktopsArray = desktopsForActivity(currentActivity())
for (var j = 0; j < desktopsArray.length; j++) {
    desktopsArray[j].wallpaperPlugin = "org.kde.image"
    desktopsArray[j].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    desktopsArray[j].writeConfig("Image", "file:///usr/share/wallpapers/Ultima/")
}
