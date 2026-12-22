import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

// One Metro tile. It flips in when Start opens; a live tile turns over like a card to show its back face.
Item {
    id: tile
    property string appId
    property string name
    property string iconName
    property color tileColor: "#5B3A22"
    property var liveLines: []
    property bool flipped: false
    property int order: 0
    signal launch(string id)

    // entrance: each tile swings in on its left edge, one after another
    property real enter: 1
    function playIn() { enter = 0; enterAnim.restart() }
    SequentialAnimation {
        id: enterAnim
        PauseAnimation { duration: 30 + tile.order * 45 }
        NumberAnimation { target: tile; property: "enter"; from: 0; to: 1; duration: 420; easing.type: Easing.OutBack; easing.overshoot: 1.2 }
    }
    opacity: Math.min(1, enter * 1.6)
    transform: Rotation { origin.x: 0; origin.y: tile.height / 2; axis.x: 0; axis.y: 1; axis.z: 0; angle: (1 - tile.enter) * -80 }

    // live: the card turns over around its middle
    property real turn: flipped ? 180 : 0
    Behavior on turn { NumberAnimation { duration: 650; easing.type: Easing.InOutCubic } }

    Item {
        id: card
        anchors.fill: parent
        transform: Rotation { origin.x: card.width / 2; origin.y: card.height / 2; axis.x: 1; axis.y: 0; axis.z: 0; angle: tile.turn }

        Rectangle { // front
            anchors.fill: parent; radius: 6; color: tile.tileColor
            visible: tile.turn < 90
            Rectangle { anchors.fill: parent; radius: 6; gradient: Gradient { // brushed finish, same as the landing page
                GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.14) }
                GradientStop { position: 0.45; color: "transparent" } } }
            Kirigami.Icon { anchors.centerIn: parent; source: tile.iconName
                width: Math.min(tile.width, tile.height) * 0.38; height: width }
            Text { anchors { left: parent.left; bottom: parent.bottom; margins: 10 }
                text: tile.name; color: "white"; font.family: "Archivo"; font.weight: Font.Bold; font.pixelSize: 12
                width: tile.width - 20; elide: Text.ElideRight }
        }
        Rectangle { // back (live): drawn upside down so it reads the right way once turned
            anchors.fill: parent; radius: 6; color: Qt.darker(tile.tileColor, 1.15)
            visible: tile.turn >= 90
            transform: Rotation { origin.x: tile.width / 2; origin.y: tile.height / 2; axis.x: 1; axis.y: 0; axis.z: 0; angle: 180 }
            ColumnLayout {
                anchors.fill: parent; anchors.margins: 10; spacing: 2
                Kirigami.Icon { source: tile.iconName; implicitWidth: 26; implicitHeight: 26; visible: tile.width > tile.height * 1.5 || tile.height > 120 }
                Item { Layout.fillHeight: true }
                Repeater { model: tile.liveLines
                    Text { text: modelData; color: "white"; font.family: "Archivo"; font.pixelSize: tile.width > 150 ? 16 : 13
                        font.weight: Font.DemiBold; Layout.fillWidth: true; elide: Text.ElideRight } }
                Text { text: tile.name; color: Qt.rgba(1, 1, 1, 0.7); font.family: "Archivo"; font.pixelSize: 11; Layout.fillWidth: true; elide: Text.ElideRight }
            }
        }
    }
    MouseArea { anchors.fill: parent; onClicked: tile.launch(tile.appId)
        onPressed: tile.scale = 0.96; onReleased: tile.scale = 1; onCanceled: tile.scale = 1 }
    Behavior on scale { NumberAnimation { duration: 90 } }
    Accessible.role: Accessible.Button
    Accessible.name: tile.name
}
