// Ultima Assistant panel: a glass chat panel on the taskbar. It runs
// `ultima-assistant --json` and shows each step as it happens. Steps that
// install apps or move files come back as "ask" and wait for Allow.
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as QQC2
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents
import org.kde.plasma.extras as PlasmaExtras
import org.kde.plasma.plasma5support as P5Support
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root
    property bool busy: false
    Plasmoid.icon: "ultima-assistant"
    toolTipMainText: "Ultima Assistant"
    toolTipSubText: "Ask your PC to do things. Meta+Space for a quick ask."
    switchWidth: Kirigami.Units.gridUnit * 16
    switchHeight: Kirigami.Units.gridUnit * 20

    function q(s) { return "'" + String(s).replace(/'/g, "'\\''") + "'" }
    function run(args, note) {
        busy = true
        exec.connectSource("ultima-assistant --json " + args + " #" + Date.now())
    }
    function ask(text) {
        text = text.trim()
        if (!text || busy) return
        chat.append({ kind: "you", text: text, tool: "", args: "", done: false })
        run(q(text))
    }
    function allow(index) {
        const m = chat.get(index)
        chat.setProperty(index, "done", true)
        run("--do " + q(m.tool) + " " + q(m.args))
    }

    P5Support.DataSource {
        id: exec
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => {
            disconnectSource(source)
            root.busy = false
            const lines = String(data.stdout || "").split("\n")
            for (const line of lines) {
                if (!line.trim()) continue
                let m
                try { m = JSON.parse(line) } catch (e) { continue }
                if (m.type === "step")
                    chat.append({ kind: m.ok ? "ok" : "fail", text: m.label + (m.result ? " · " + m.result : ""), tool: "", args: "", done: true })
                else if (m.type === "ask")
                    chat.append({ kind: "ask", text: m.label, tool: m.tool, args: JSON.stringify(m.args), done: false })
                else if (m.type === "reply" && m.text)
                    chat.append({ kind: "bot", text: m.text, tool: "", args: "", done: true })
            }
            if (data["exit code"] && !lines.join("").trim())
                chat.append({ kind: "fail", text: String(data.stderr || "The assistant could not run.").slice(0, 300), tool: "", args: "", done: true })
            list.positionViewAtEnd()
        }
    }

    ListModel { id: chat }

    fullRepresentation: PlasmaExtras.Representation {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 24
        Layout.preferredHeight: Kirigami.Units.gridUnit * 30
        Layout.minimumWidth: Kirigami.Units.gridUnit * 16
        Layout.minimumHeight: Kirigami.Units.gridUnit * 18
        collapseMarginsHint: true

        header: PlasmaExtras.PlasmoidHeading {
            RowLayout {
                anchors.fill: parent
                Kirigami.Icon { source: "ultima-assistant"; Layout.preferredWidth: Kirigami.Units.iconSizes.medium; Layout.preferredHeight: width }
                ColumnLayout {
                    spacing: 0
                    Layout.fillWidth: true
                    PlasmaExtras.Heading { level: 3; text: "Ultima Assistant" }
                    PlasmaComponents.Label { text: root.busy ? "Working…" : "Local AI on this PC"; opacity: 0.7; font: Kirigami.Theme.smallFont }
                }
                PlasmaComponents.ToolButton {
                    icon.name: "edit-undo"
                    text: "Undo"
                    display: QQC2.AbstractButton.IconOnly
                    enabled: !root.busy
                    onClicked: root.run("--undo")
                    PlasmaComponents.ToolTip { text: "Undo the last request" }
                }
                PlasmaComponents.ToolButton {
                    icon.name: "edit-clear-history"
                    display: QQC2.AbstractButton.IconOnly
                    onClicked: chat.clear()
                    PlasmaComponents.ToolTip { text: "Clear the conversation" }
                }
            }
        }

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: Kirigami.Units.smallSpacing * 2

            PlasmaComponents.ScrollView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                ListView {
                    id: list
                    model: chat
                    spacing: Kirigami.Units.smallSpacing * 2
                    clip: true
                    delegate: ColumnLayout {
                        width: ListView.view.width
                        Rectangle {
                            Layout.alignment: model.kind === "you" ? Qt.AlignRight : Qt.AlignLeft
                            Layout.maximumWidth: parent.width * 0.88
                            Layout.preferredWidth: Math.min(parent.width * 0.88, label.implicitWidth + Kirigami.Units.largeSpacing * 2)
                            implicitHeight: col.implicitHeight + Kirigami.Units.largeSpacing
                            radius: Kirigami.Units.cornerRadius * 2
                            color: model.kind === "you" ? Kirigami.Theme.highlightColor
                                 : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.08)
                            border.color: Qt.rgba(1, 1, 1, 0.18)
                            ColumnLayout {
                                id: col
                                anchors.fill: parent
                                anchors.margins: Kirigami.Units.largeSpacing / 2
                                PlasmaComponents.Label {
                                    id: label
                                    Layout.fillWidth: true
                                    wrapMode: Text.Wrap
                                    color: model.kind === "you" ? Kirigami.Theme.highlightedTextColor : Kirigami.Theme.textColor
                                    text: (model.kind === "ok" ? "✓ " : model.kind === "fail" ? "✗ " : model.kind === "ask" ? "May I " : "")
                                          + (model.kind === "ask" ? model.text.charAt(0).toLowerCase() + model.text.slice(1) + "?" : model.text)
                                }
                                RowLayout {
                                    visible: model.kind === "ask" && !model.done
                                    PlasmaComponents.Button { text: "Allow"; icon.name: "dialog-ok"; onClicked: root.allow(index) }
                                    PlasmaComponents.Button { text: "Not now"; onClicked: chat.setProperty(index, "done", true) }
                                }
                            }
                        }
                    }
                }
            }

            PlasmaComponents.Label {
                visible: chat.count === 0
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                opacity: 0.75
                text: "Try: “tidy my Downloads”, “make it dark with a purple accent”, “install VLC”, “remember that I code in Python”, or “undo”."
            }

            RowLayout {
                Layout.fillWidth: true
                PlasmaComponents.TextField {
                    id: input
                    Layout.fillWidth: true
                    placeholderText: "Ask Ultima to do something"
                    enabled: !root.busy
                    onAccepted: { root.ask(text); text = "" }
                    Component.onCompleted: forceActiveFocus()
                }
                PlasmaComponents.Button {
                    icon.name: "go-up"
                    enabled: !root.busy && input.text.length > 0
                    onClicked: { root.ask(input.text); input.text = "" }
                }
            }
        }
    }
}
