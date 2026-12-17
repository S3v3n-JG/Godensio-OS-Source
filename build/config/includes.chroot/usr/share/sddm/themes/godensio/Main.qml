import QtQuick
import QtQuick.Layouts
import QtQuick.Controls

Rectangle {
    id: root
    color: "#E3E0D8"
    property string userName: userModel.lastUser
    Repeater { model: userModel; delegate: Item { Component.onCompleted: if (index === 0 && root.userName === "") root.userName = model.name } }
    Image { anchors.fill: parent; source: config.background; fillMode: Image.PreserveAspectCrop }

    // Brand plate
    Row { x: 64; y: 56; spacing: 12
        Image { source: "/usr/share/pixmaps/godensio.png"; width: 44; height: 44 }
        Text { text: "Godensio"; font.family: "Archivo"; font.weight: Font.ExtraBold; font.pixelSize: 21; color: "#2B2620"; anchors.verticalCenter: parent.verticalCenter } }

    // Dial window clock, like the landing page
    Rectangle {
        x: 64; y: 126; width: Math.min(640, root.width * 0.45); height: 220; radius: 16
        gradient: Gradient { GradientStop { position: 0; color: "#1D150D" } GradientStop { position: 1; color: "#4A2C10" } }
        Rectangle { x: parent.width * 0.74; y: 8; width: 3; height: parent.height - 16; color: "#E23B21"; opacity: 0.9 }
        Column { x: 28; y: 40
            Text { id: clock; color: "#F3E9D2"; font.family: "Archivo"; font.weight: Font.Light; font.pixelSize: 110
                text: Qt.formatTime(new Date(), "h:mm") }
            Text { color: "#CDBB9A"; font.family: "Archivo"; font.pixelSize: 22; text: Qt.formatDate(new Date(), "dddd, MMMM d") } }
        Timer { interval: 10000; running: true; repeat: true; onTriggered: clock.text = Qt.formatTime(new Date(), "h:mm") }
    }

    // Sign-in panel with walnut frame
    Rectangle {
        anchors { right: parent.right; rightMargin: 90; verticalCenter: parent.verticalCenter }
        width: 380; height: 360; radius: 22; color: "#5B3A22"
        Rectangle { anchors.fill: parent; anchors.margins: 6; radius: 18
            gradient: Gradient { GradientStop { position: 0; color: "#E9E6DF" } GradientStop { position: 1; color: "#CFCBC2" } }
            ColumnLayout { anchors.fill: parent; anchors.margins: 28; spacing: 12
                Rectangle { Layout.alignment: Qt.AlignHCenter; width: 96; height: 96; radius: 48; color: "#F0A53A"
                    Text { anchors.centerIn: parent; text: (root.userName || "G").charAt(0).toUpperCase(); font.pixelSize: 40; font.weight: Font.ExtraBold; color: "#2B2620" } }
                Text { Layout.alignment: Qt.AlignHCenter; text: root.userName; font.family: "Archivo"; font.pixelSize: 24; font.weight: Font.ExtraBold; color: "#2B2620" }
                Text { Layout.alignment: Qt.AlignHCenter; text: "Local profile · stored on this device"; color: "#5A5247"; font.pixelSize: 13 }
                RowLayout { Layout.fillWidth: true
                    TextField { id: pin; Layout.fillWidth: true; echoMode: TextInput.Password; placeholderText: "PIN or password"; focus: true
                        onAccepted: sddm.login(root.userName, text, sessionModel.lastIndex) }
                    Button { text: "→"; onClicked: sddm.login(root.userName, pin.text, sessionModel.lastIndex); Accessible.name: "Sign in" } }
                Text { id: msg; Layout.alignment: Qt.AlignHCenter; color: "#C4301A"; font.pixelSize: 13 }
            }
        }
    }
    Connections { target: sddm
        function onLoginFailed() { msg.text = "That PIN is not right. Try again."; pin.text = "" } }
}
