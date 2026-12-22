import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents
import org.kde.plasma.plasma5support as P5Support
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root
    // In tablet mode Start fills the screen, like the Godensio tablet home
    readonly property bool tablet: Kirigami.Settings.tabletMode
    preferredRepresentation: compactRepresentation

    // Live content on the back of each tile: only real information from this computer (godensio-live), refreshed every minute
    property var live: ({})
    P5Support.DataSource {
        id: liveSource; engine: "executable"; connectedSources: []
        onNewData: (source, data) => { try { root.live = JSON.parse(data["stdout"] || "{}") } catch (e) {} ; disconnectSource(source) }
    }
    Timer { interval: 60000; running: true; repeat: true; triggeredOnStart: true; onTriggered: liveSource.connectSource("godensio-live") }
    readonly property var colors: ({
        "godensio-office-desk": "#C4301A", "godensio-mix-desk": "#A8651B", "godensio-email-desk": "#1E6FB8",
        "godensio-teacher-desk": "#7A5CFF", "godensio-studio-desk": "#5B3A22", "godensio-song-mastering-desk": "#2A1A0C",
        "godensio-video-editing-desk": "#2E1F55", "godensio-stream-desk": "#B81D24", "org.kde.discover": "#1E7A46",
        "systemsettings": "#5A5247", "org.kde.dolphin": "#5B3A22", "firefox-esr": "#2C6FD6", "godensio-link": "#1E7A46",
        "org.kde.kclock": "#2E1F55", "org.kde.kweather": "#2C6FD6"
    })

    P5Support.DataSource {
        id: runner
        engine: "executable"
        connectedSources: []
        onNewData: (source) => disconnectSource(source)
    }
    function launch(id) {
        runner.connectSource("godensio-open " + id)
        root.expanded = false
    }
    readonly property var names: ({
        "org.kde.discover": "Store", "systemsettings": "Settings", "org.kde.dolphin": "Files", "firefox-esr": "Firefox",
        "org.kde.kclock": "Clock", "org.kde.kweather": "Weather", "godensio-link": "Phone Link", "godensio-themes": "Theme store",
        "godensio-video-editing-desk": "Video Desk", "godensio-song-mastering-desk": "Mastering Desk", "org.kde.konsole": "Terminal"
    })
    function run(cmd) { runner.connectSource(cmd); root.expanded = false }
    function niceName(id) {
        if (names[id]) return names[id]
        return id.replace(/^godensio-/, "").replace(/^org\.kde\./, "").split(/[-.]/)
                 .map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(" ")
    }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: Kirigami.Units.iconSizes.medium
        hoverEnabled: true
        onClicked: { root.expanded = !root.expanded; spin.restart() }
        // the Godensio OS medallion; it spins once when you open Start
        Kirigami.Icon {
            id: medal
            anchors.centerIn: parent; source: "godensio-os"; width: parent.height * 0.86; height: width
            scale: parent.containsPress ? 0.9 : (parent.containsMouse ? 1.06 : 1)
            Behavior on scale { NumberAnimation { duration: 120 } }
            transform: Rotation { id: rot; origin.x: medal.width / 2; origin.y: medal.height / 2; axis.x: 0; axis.y: 1; axis.z: 0; angle: 0 }
        }
        NumberAnimation { id: spin; target: rot; property: "angle"; from: 0; to: 360; duration: 650; easing.type: Easing.OutCubic }
        Accessible.name: "Start"
    }

    fullRepresentation: Item {
        id: full
        Layout.preferredWidth: root.tablet ? Screen.width : Kirigami.Units.gridUnit * 44
        Layout.preferredHeight: root.tablet ? Screen.height : Kirigami.Units.gridUnit * 36
        readonly property real cell: (width - Kirigami.Units.largeSpacing * 2 - 5 * 10) / 6
        // typing straight away searches, like any start menu
        Connections { target: root; function onExpandedChanged() { if (root.expanded) { search.forceActiveFocus(); full.playTiles() } } }
        // tiles flip in one after another each time Start opens
        function playTiles() { for (let i = 0; i < grid.children.length; i++) { const t = grid.children[i]; if (t.playIn) t.playIn() } }
        Component.onCompleted: full.playTiles()

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: Kirigami.Units.largeSpacing
            spacing: Kirigami.Units.largeSpacing
            RowLayout {
                Kirigami.Icon { source: "godensio-os"; implicitWidth: 40; implicitHeight: 40 }
                Kirigami.Heading { text: "Godensio"; level: 1; font.family: "Archivo"; font.weight: Font.ExtraBold }
                Item { Layout.fillWidth: true }
                PlasmaComponents.TextField { id: search; placeholderText: "Search apps, files, settings"; Layout.preferredWidth: Kirigami.Units.gridUnit * 16
                    onAccepted: {
                        const q = text.toLowerCase().trim(); if (!q) return
                        const tl = Plasmoid.configuration.tiles; const ids = (Array.isArray(tl) ? tl : String(tl).split(",")).map(t => String(t).split("|")[0])
                        const hit = ids.find(id => root.niceName(id).toLowerCase().indexOf(q) >= 0)
                        if (hit) { root.run("godensio-open " + hit); text = "" }
                        else runner.connectSource("krunner --replace -- '" + text.replace(/'/g, "") + "'")
                    } }
            }
            GridLayout {
                id: grid
                columns: 6; rowSpacing: 10; columnSpacing: 10
                Layout.fillWidth: true
                Repeater {
                    model: Plasmoid.configuration.tiles
                    Tile {
                        readonly property var parts: modelData.split("|")
                        appId: parts[0]
                        order: index
                        name: root.niceName(parts[0])
                        iconName: parts[0]
                        tileColor: root.colors[parts[0]] || "#5B3A22"
                        liveLines: root.live[parts[0]] || []
                        Layout.columnSpan: Number(parts[1]); Layout.rowSpan: Number(parts[2])
                        Layout.preferredWidth: Number(parts[1]) * cell + (Number(parts[1]) - 1) * 10
                        Layout.preferredHeight: Number(parts[2]) * 84 + (Number(parts[2]) - 1) * 10
                        onLaunch: (id) => root.launch(id)
                    }
                }
            }
            Item { Layout.fillHeight: true }
            // profile and power, like the bottom of the Godensio launcher's Start
            RowLayout {
                Layout.fillWidth: true; spacing: 8
                Rectangle { width: 34; height: 34; radius: 17; color: "#F0A53A"
                    Text { anchors.centerIn: parent; text: (userName.text || "G").charAt(0).toUpperCase(); font.family: "Archivo"; font.weight: Font.ExtraBold; font.pixelSize: 16; color: "#2B2620" } }
                PlasmaComponents.Label { id: userName; text: ""; font.family: "Archivo"; font.weight: Font.Bold
                    Component.onCompleted: runner2.connectSource("sh -c 'getent passwd \"$USER\" | cut -d: -f5 | cut -d, -f1 | grep . || echo \"$USER\"'") }
                Item { Layout.fillWidth: true }
                Repeater {
                    model: [["Lock", "system-lock-screen", "loginctl lock-session"],
                            ["Sign out", "system-log-out", "sh -c 'loginctl terminate-session \"$XDG_SESSION_ID\"'"],
                            ["Sleep", "system-suspend", "systemctl suspend"],
                            ["Restart", "system-reboot", "systemctl reboot"],
                            ["Shut down", "system-shutdown", "systemctl poweroff"]]
                    PlasmaComponents.ToolButton { text: modelData[0]; icon.name: modelData[1]
                        onClicked: root.run(modelData[2]) }
                }
            }
        }
        P5Support.DataSource {
            id: runner2; engine: "executable"; connectedSources: []
            onNewData: (source, data) => { userName.text = (data["stdout"] || "").trim(); disconnectSource(source) }
        }
        Timer { // flip one live tile at a time
            interval: 1800; repeat: true; running: Plasmoid.configuration.liveTiles && root.expanded
            onTriggered: {
                const live = []
                for (let i = 0; i < grid.children.length; i++) { const t = grid.children[i]; if (t.liveLines && t.liveLines.length) live.push(t) }
                if (live.length) { const t = live[Math.floor(Math.random() * live.length)]; t.flipped = !t.flipped }
            }
        }
    }
}
