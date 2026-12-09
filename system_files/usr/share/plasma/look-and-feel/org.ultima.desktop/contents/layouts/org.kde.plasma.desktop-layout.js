// Ultima (default): one floating taskbar at the bottom. The start button and
// pinned apps sit in the middle, like Windows 11; status icons, clock and
// "show desktop" sit on the right. Weather sits on the far left.

var taskbar = new Panel
taskbar.location = "bottom"
taskbar.height = 2 * Math.ceil(gridUnit * 2.8 / 2)
taskbar.floating = true

taskbar.addWidget("org.kde.plasma.weather")
taskbar.addWidget("org.kde.plasma.panelspacer")

var start = taskbar.addWidget("org.kde.plasma.kickoff")
start.currentConfigGroup = ["General"]
start.writeConfig("icon", "ultima-start")
start.writeConfig("favoritesDisplay", "0")
start.writeConfig("applicationsDisplay", "1")

// Ultima Assistant, right next to Start
taskbar.addWidget("org.ultima.assistant")

var tasks = taskbar.addWidget("org.kde.plasma.icontasks")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", [
    "applications:org.kde.dolphin.desktop",
    "applications:com.google.Chrome.desktop",
    "applications:com.visualstudio.code.desktop",
    "applications:org.libreoffice.LibreOffice.desktop",
    "applications:com.usebottles.bottles.desktop",
    "applications:org.kde.discover.desktop",
    "applications:systemsettings.desktop"
])
tasks.writeConfig("iconSpacing", "2")

taskbar.addWidget("org.kde.plasma.panelspacer")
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
