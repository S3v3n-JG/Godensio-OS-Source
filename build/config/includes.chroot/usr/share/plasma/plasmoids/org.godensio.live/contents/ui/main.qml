import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents
import org.kde.kirigami as Kirigami
import org.kde.plasma.private.mpris as Mpris
import org.kde.notificationmanager as NotificationManager

// Live Activities: a dial-window pill (amber glow, like the landing page) showing what is happening right now.
PlasmoidItem {
    id: root
    Mpris.Mpris2Model { id: media }
    readonly property var player: media.currentPlayer
    readonly property bool playing: player && player.playbackStatus === Mpris.PlaybackStatus.Playing
    NotificationManager.Notifications {
        id: jobs
        showNotifications: false
        showJobs: true
        groupMode: NotificationManager.Notifications.GroupDisabled
    }
    readonly property int count: (player ? 1 : 0) + jobs.count
    Plasmoid.status: count > 0 ? PlasmaCore.Types.ActiveStatus : PlasmaCore.Types.PassiveStatus
    preferredRepresentation: compactRepresentation

    component Dial: Rectangle {
        radius: height / 2
        gradient: Gradient { GradientStop { position: 0; color: "#1D150D" } GradientStop { position: 1; color: "#4A2C10" } }
        border.color: Qt.rgba(1, 0.86, 0.63, 0.12)
    }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: pill.implicitWidth
        onClicked: root.expanded = !root.expanded
        Dial {
            id: pill
            anchors.verticalCenter: parent.verticalCenter
            implicitWidth: row.implicitWidth + 20; height: parent.height * 0.8
            RowLayout {
                id: row; anchors.centerIn: parent; spacing: 8
                Kirigami.Icon { source: root.player ? (root.player.iconName || "godensio-mix-desk") : "godensio"; implicitWidth: 22; implicitHeight: 22 }
                PlasmaComponents.Label { text: root.player ? root.player.track : (jobs.count ? jobs.count + " in progress" : "Nothing live")
                    color: "#F3E9D2"; font.family: "Archivo"; font.weight: Font.Bold; elide: Text.ElideRight; Layout.maximumWidth: 180 }
                Row { spacing: 2; visible: root.playing  // amber level meter
                    Repeater { model: 4; Rectangle { width: 3; height: 6 + (index % 2) * 6; radius: 1.5; color: "#F0A53A"
                        SequentialAnimation on height { loops: Animation.Infinite; running: root.playing
                            NumberAnimation { to: 14; duration: 300 + index * 70 } NumberAnimation { to: 4; duration: 300 + index * 70 } } } } }
                PlasmaComponents.Label { visible: root.count > 1; text: "+" + (root.count - 1); color: "#FFD38C"; font.pixelSize: 11 }
            }
        }
    }

    fullRepresentation: ColumnLayout {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 22
        spacing: 8
        Dial { visible: !!root.player; Layout.fillWidth: true; implicitHeight: 64; radius: 16
            RowLayout { anchors.fill: parent; anchors.margins: 12
                ColumnLayout { Layout.fillWidth: true
                    PlasmaComponents.Label { text: root.player ? root.player.track : ""; color: "#F3E9D2"; font.weight: Font.Bold }
                    PlasmaComponents.Label { text: root.player ? root.player.artist + " · " + root.player.identity : ""; color: "#CDBB9A"; font.pixelSize: 12 } }
                PlasmaComponents.Button { text: root.playing ? "Pause" : "Play"; onClicked: root.player.PlayPause() } } }
        Repeater {
            model: jobs
            Dial { Layout.fillWidth: true; implicitHeight: 60; radius: 16
                ColumnLayout { anchors.fill: parent; anchors.margins: 12; spacing: 4
                    PlasmaComponents.Label { text: model.summary || model.applicationName; color: "#F3E9D2"; font.weight: Font.Bold; elide: Text.ElideRight; Layout.fillWidth: true }
                    Rectangle { Layout.fillWidth: true; height: 5; radius: 3; color: Qt.rgba(1, 1, 1, 0.12)
                        Rectangle { width: parent.width * (model.percentage || 0) / 100; height: parent.height; radius: 3; color: "#F0A53A" } } } }
        }
        PlasmaComponents.Label { visible: root.count === 0; text: "No live activities right now"; Layout.alignment: Qt.AlignHCenter }
    }
}
