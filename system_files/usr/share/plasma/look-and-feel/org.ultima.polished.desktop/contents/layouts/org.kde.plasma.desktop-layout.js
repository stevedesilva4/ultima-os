// Ultima Polished: a slim top bar and a floating dock, inspired by macOS.

// Top bar: launcher, the focused app's menus, then status icons and clock
var bar = new Panel
bar.location = "top"
bar.height = Math.round(gridUnit * 1.6)
bar.floating = false
bar.addWidget("org.kde.plasma.kickoff")
bar.addWidget("org.kde.plasma.appmenu")
bar.addWidget("org.kde.plasma.panelspacer")
bar.addWidget("org.ultima.assistant")
bar.addWidget("org.kde.plasma.systemtray")
var clock = bar.addWidget("org.kde.plasma.digitalclock")
clock.currentConfigGroup = ["Appearance"]
clock.writeConfig("showDate", "true")
clock.writeConfig("dateFormat", "custom")
clock.writeConfig("customDateFormat", "ddd d MMM")
clock.writeConfig("dateDisplayFormat", "BesideTime")

// Dock: centered, floating, only as wide as its icons, hides when a window
// covers it
var dock = new Panel
dock.location = "bottom"
dock.height = 2 * Math.ceil(gridUnit * 3 / 2)
dock.floating = true
dock.lengthMode = "fit"
dock.alignment = "center"
dock.hiding = "dodgewindows"
var tasks = dock.addWidget("org.kde.plasma.icontasks")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", [
    "applications:org.kde.dolphin.desktop",
    "applications:com.google.Chrome.desktop",
    "applications:com.visualstudio.code.desktop",
    "applications:org.kde.konsole.desktop",
    "applications:org.kde.discover.desktop",
    "applications:systemsettings.desktop"
])
tasks.writeConfig("iconSpacing", "2")
dock.addWidget("org.kde.plasma.marginsseparator")
dock.addWidget("org.kde.plasma.trash")

// Wallpaper
var desktopsArray = desktopsForActivity(currentActivity())
for (var j = 0; j < desktopsArray.length; j++) {
    desktopsArray[j].wallpaperPlugin = "org.kde.image"
    desktopsArray[j].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    desktopsArray[j].writeConfig("Image", "file:///usr/share/wallpapers/Ultima/")
}
