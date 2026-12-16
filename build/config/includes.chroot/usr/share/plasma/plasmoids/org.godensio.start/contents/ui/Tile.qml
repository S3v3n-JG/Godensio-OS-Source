import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

// One Metro tile. The front shows the app; a live tile flips up to show its back face.
Item {
    id: tile
    property string appId
    property string name
    property string iconName
    property color tileColor: "#5B3A22"
    property var liveLines: []
    property bool flipped: false
    signal launch(string id)
    clip: true

    Rectangle {
        anchors.fill: parent
        radius: 6
        color: tile.tileColor
        // brushed finish, same as the landing page
        Rectangle { anchors.fill: parent; radius: 6; gradient: Gradient {
            GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.14) }
            GradientStop { position: 0.45; color: "transparent" } } }
    }
    Item {
        id: faces
        width: parent.width; height: parent.height * 2
        y: tile.flipped ? -parent.height : 0
        Behavior on y { NumberAnimation { duration: 700; easing.type: Easing.InOutCubic } }

        Item { // front
            width: tile.width; height: tile.height
            Kirigami.Icon { anchors.centerIn: parent; source: tile.iconName; isMask: true; color: "white"
                width: Math.min(tile.width, tile.height) * 0.38; height: width }
            Text { anchors { left: parent.left; bottom: parent.bottom; margins: 10 }
                text: tile.name; color: "white"; font.family: "Archivo"; font.weight: Font.Bold; font.pixelSize: 12
                width: tile.width - 20; elide: Text.ElideRight }
        }
        Item { // back (live)
            y: tile.height; width: tile.width; height: tile.height
            ColumnLayout {
                anchors.fill: parent; anchors.margins: 10; spacing: 2
                Kirigami.Icon { source: tile.iconName; implicitWidth: 26; implicitHeight: 26; visible: tile.width > tile.height * 1.5 || tile.height > 120 }
                Item { Layout.fillHeight: true }
                Repeater { model: tile.liveLines
                    Text { text: modelData; color: "white"; font.family: "Archivo"; font.pixelSize: tile.width > 150 ? 16 : 13
                        font.weight: Font.DemiBold; Layout.fillWidth: true; elide: Text.ElideRight } }
            }
        }
    }
    MouseArea { anchors.fill: parent; onClicked: tile.launch(tile.appId)
        onPressed: tile.scale = 0.97; onReleased: tile.scale = 1 }
    Behavior on scale { NumberAnimation { duration: 90 } }
    Accessible.role: Accessible.Button
    Accessible.name: tile.name
}
