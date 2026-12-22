// Godensio sign-in: the front panel of the Godensio receiver, as on the landing page.
import QtQuick
import QtQuick.Layouts
import QtQuick.Controls

Rectangle {
    id: root
    width: 1920; height: 1080
    readonly property color alu: "#E3E0D8"
    readonly property color ink: "#2B2620"
    readonly property color ink2: "#6B6357"
    readonly property color glass: "#1D150D"
    readonly property color amber: "#F0A53A"
    readonly property color cream: "#F3E9D2"
    readonly property color needle: "#E23B21"
    readonly property color walnut: "#5B3A22"
    readonly property string face: "Archivo"

    property int userIndex: 0
    property string userName: ""
    property string realName: ""
    property var now: new Date()
    // 0 while the start-up medallion is on screen, 1 once the receiver has risen in
    property real reveal: 0
    property bool welcome: false

    gradient: Gradient {
        GradientStop { position: 0; color: "#EBE8E1" }
        GradientStop { position: 0.4; color: root.alu }
        GradientStop { position: 1; color: "#D6D2C9" }
    }

    // Users: pick the last one who signed in, the knob and arrows step through the others
    Repeater {
        id: users; model: userModel
        delegate: Item {
            property string uname: model.name
            property string rname: model.realName || ""
            Component.onCompleted: {
                if (model.name === userModel.lastUser || (index === 0 && root.userName === "")) { root.userIndex = index; root.userName = model.name; root.realName = rname }
            }
        }
    }
    function pickUser(step) {
        if (users.count < 2) return
        userIndex = (userIndex + step + users.count) % users.count
        var it = users.itemAt(userIndex); userName = it.uname; realName = it.rname
        knob.rotation += step * 36; pin.text = ""; msg.text = ""; pin.forceActiveFocus()
    }
    function signIn() { if (pin.text.length) { lampTxt.text = "Tuning"; sddm.login(userName, pin.text, sessionModel.lastIndex) } }

    // ---------- opening: the start-up's last picture, then the medallion zooms toward you and the screen opens through it ----------
    SequentialAnimation {
        running: true
        PauseAnimation { duration: 250 }
        ParallelAnimation {
            NumberAnimation { target: intro; property: "zoom"; from: 1; to: 7; duration: 1100; easing.type: Easing.InCubic }
            NumberAnimation { target: intro; property: "opacity"; from: 1; to: 0; duration: 1100; easing.type: Easing.InQuad }
            SequentialAnimation { PauseAnimation { duration: 500 }
                NumberAnimation { target: root; property: "reveal"; from: 0; to: 1; duration: 750; easing.type: Easing.OutCubic } }
        }
        ScriptAction { script: { intro.visible = false; pin.forceActiveFocus() } }
    }

    Timer { interval: 1000; running: true; repeat: true; onTriggered: root.now = new Date() }

    // brushed aluminium grain over the whole screen
    Canvas {
        anchors.fill: parent; opacity: 0.55
        onPaint: { var c = getContext("2d"); c.fillStyle = "rgba(255,255,255,0.18)"; for (var y = 0; y < height; y += 3) c.fillRect(0, y, width, 1) }
    }

    // brand
    Row {
        x: 56; y: 44; spacing: 12
        Image { source: "/usr/share/pixmaps/godensio-os.png"; width: 46; height: 46; smooth: true; mipmap: true }
        Text { text: "Godensio OS"; font.family: root.face; font.weight: Font.ExtraBold; font.pixelSize: 22; color: root.ink; anchors.verticalCenter: parent.verticalCenter }
    }

    // ---------- the receiver ----------
    Item {
        id: receiver
        width: Math.min(1040, root.width - 160); height: 500
        anchors.centerIn: parent; anchors.verticalCenterOffset: 10 + (1 - root.reveal) * 60
        opacity: root.reveal
        scale: 0.94 + 0.06 * root.reveal

        // walnut cabinet: 1 px dark edge, 10 px walnut
        Rectangle { anchors.fill: parent; anchors.margins: -11; radius: 33; color: "#3D2616" }
        Rectangle { anchors.fill: parent; anchors.margins: -10; radius: 32; color: root.walnut
            Rectangle { anchors.fill: parent; radius: 32; color: "transparent"; border.color: Qt.rgba(1, 0.85, 0.6, 0.10); border.width: 1 } }
        // the aluminium face plate
        Rectangle {
            id: plate; anchors.fill: parent; radius: 22; clip: true
            gradient: Gradient { GradientStop { position: 0; color: "#E9E6DF" } GradientStop { position: 1; color: "#CFCBC2" } }
            Canvas { // vertical brushing
                anchors.fill: parent
                onPaint: { var c = getContext("2d"); c.beginPath(); c.roundedRect(0, 0, width, height, 22, 22); c.clip()
                    for (var x = 0; x < width; x += 3) { c.fillStyle = "rgba(255,255,255,0.22)"; c.fillRect(x, 0, 1, height); c.fillStyle = "rgba(0,0,0,0.03)"; c.fillRect(x + 2, 0, 1, height) } }
            }
            Rectangle { anchors { left: parent.left; right: parent.right; top: parent.top } height: 1; color: "white" }
        }
        // screws
        Repeater { model: 2
            Rectangle { x: index ? receiver.width - 23 : 12; y: 12; width: 11; height: 11; radius: 6
                gradient: Gradient { GradientStop { position: 0; color: "#FFFFFF" } GradientStop { position: 0.6; color: "#9C978D" } GradientStop { position: 1; color: "#6E695F" } } } }

        // header: name plate and the lamp
        RowLayout {
            x: 32; y: 22; width: receiver.width - 64
            Text { text: "Godensio tuner"; font.family: root.face; font.weight: Font.Bold; font.pixelSize: 15; color: root.ink2 }
            Item { Layout.fillWidth: true }
            Row { spacing: 8
                Rectangle { width: 10; height: 10; radius: 5; anchors.verticalCenter: parent.verticalCenter; color: root.amber
                    Rectangle { anchors.centerIn: parent; width: 22; height: 22; radius: 11; color: Qt.rgba(0.94, 0.65, 0.23, 0.30); z: -1 } }
                Text { id: lampTxt; text: "Ready"; font.family: root.face; font.weight: Font.DemiBold; font.pixelSize: 15; color: root.ink2 }
            }
        }

        // ---------- dial window ----------
        Rectangle {
            id: dial
            x: 26; y: 58; width: receiver.width - 52; height: 250; radius: 14; clip: true
            gradient: Gradient {
                GradientStop { position: 0; color: root.glass }
                GradientStop { position: 0.55; color: "#2A1A0C" }
                GradientStop { position: 1; color: "#4A2C10" }
            }
            // printed scale: long ticks every 22 px, fine ticks every 5.5 px
            Canvas {
                anchors.fill: parent
                onPaint: { var c = getContext("2d"); c.beginPath(); c.roundedRect(0, 0, width, height, 14, 14); c.clip()
                    for (var x = 0; x < width; x += 5.5) { c.fillStyle = "rgba(243,233,210,0.35)"; c.fillRect(x, 18, 1, 14) }
                    for (var x2 = 11; x2 < width; x2 += 22) { c.fillStyle = "rgba(243,233,210,0.75)"; c.fillRect(x2, 18, 1.5, 34) }
                    c.fillStyle = "rgba(243,233,210,0.55)"; c.font = "600 12px Archivo"; c.textAlign = "center"
                    var nums = [88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108]
                    for (var i = 0; i < nums.length; i++) c.fillText(nums[i], 11 + (i + 0.5) * width / nums.length, 72) }
            }
            // the station under the needle: the time, lit amber like a tuned station
            Column {
                anchors.horizontalCenter: parent.horizontalCenter; y: 92; spacing: 6
                Item { width: timeTxt.width; height: timeTxt.height; anchors.horizontalCenter: parent.horizontalCenter
                    Repeater { model: [[0, 0, 0.30, 6], [0, 0, 0.18, 12]]
                        Text { anchors.centerIn: parent; text: timeTxt.text; font: timeTxt.font; color: "transparent"
                            style: Text.Outline; styleColor: Qt.rgba(0.94, 0.65, 0.23, modelData[2]) } }
                    Text { id: timeTxt; text: Qt.formatTime(root.now, "h:mm"); color: "#FFF6E3"
                        font.family: root.face; font.weight: Font.DemiBold; font.pixelSize: 96; style: Text.Outline; styleColor: Qt.rgba(0.94, 0.65, 0.23, 0.55) } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(root.now, "dddd, MMMM d")
                    color: Qt.rgba(1, 0.886, 0.706, 0.8); font.family: root.face; font.weight: Font.Medium; font.pixelSize: 18 }
            }
            // glass: a soft highlight at the top and amber glow from below
            Rectangle { anchors.fill: parent; radius: 14; gradient: Gradient { GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.10) } GradientStop { position: 0.38; color: "transparent" } } }
            Rectangle { anchors { left: parent.left; right: parent.right; bottom: parent.bottom } height: parent.height * 0.6; radius: 14
                gradient: Gradient { GradientStop { position: 0; color: "transparent" } GradientStop { position: 1; color: Qt.rgba(0.94, 0.65, 0.23, 0.12) } } }
            // the needle, with its red glow
            Rectangle { x: parent.width / 2 - 6; y: 8; width: 12; height: parent.height - 16; radius: 6; color: Qt.rgba(0.886, 0.231, 0.129, 0.18) }
            Rectangle { x: parent.width / 2 - 1.5; y: 8; width: 3; height: parent.height - 16
                gradient: Gradient { GradientStop { position: 0; color: "transparent" } GradientStop { position: 0.08; color: root.needle } GradientStop { position: 0.92; color: root.needle } GradientStop { position: 1; color: "transparent" } } }
            Rectangle { anchors.fill: parent; radius: 14; color: "transparent"; border.width: 1; border.color: Qt.rgba(1, 0.86, 0.63, 0.08) }
        }

        // ---------- controls: profile knob, PIN, sign in ----------
        RowLayout {
            x: 40; y: 334; width: receiver.width - 80; spacing: 28

            Column { spacing: 8
                Item { width: 96; height: 96
                    Rectangle { anchors.centerIn: parent; width: 96; height: 96; radius: 48; color: "#A39E94" }
                    Rectangle { anchors.centerIn: parent; width: 94; height: 94; radius: 47; color: "#D5D1C8" }
                    Rectangle { id: knob; anchors.centerIn: parent; width: 86; height: 86; radius: 43
                        gradient: Gradient { GradientStop { position: 0; color: "#F5F3EE" } GradientStop { position: 0.6; color: "#BDB8AD" } GradientStop { position: 1; color: "#8B867C" } }
                        Behavior on rotation { NumberAnimation { duration: 450; easing.type: Easing.OutBack } }
                        Rectangle { x: 41; y: 9; width: 4; height: 16; radius: 2; color: root.needle }
                        Text { anchors.centerIn: parent; rotation: -knob.rotation; text: (root.realName || root.userName || "G").charAt(0).toUpperCase()
                            font.family: root.face; font.weight: Font.ExtraBold; font.pixelSize: 30; color: root.ink }
                        MouseArea { anchors.fill: parent; onClicked: root.pickUser(1); onWheel: (w) => root.pickUser(w.angleDelta.y > 0 ? -1 : 1) } } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: users.count > 1 ? "Turn for profile" : "Profile"
                    font.family: root.face; font.weight: Font.DemiBold; font.pixelSize: 13; color: root.ink2 }
            }

            ColumnLayout { Layout.fillWidth: true; spacing: 6
                Text { text: root.realName || root.userName; font.family: root.face; font.weight: Font.ExtraBold; font.pixelSize: 34; color: root.ink; elide: Text.ElideRight; Layout.fillWidth: true }
                Text { text: "Local profile · stored on this device"; font.family: root.face; font.pixelSize: 15; color: root.ink2 }
                RowLayout { Layout.topMargin: 10; spacing: 10
                    TextField {
                        id: pin; Layout.preferredWidth: 340; Layout.preferredHeight: 48; focus: true
                        echoMode: TextInput.Password; placeholderText: "PIN or password"
                        font.family: root.face; font.pixelSize: 17; color: root.ink; leftPadding: 16
                        background: Rectangle { radius: 12; color: "#F4F2ED"; border.width: pin.activeFocus ? 2 : 1; border.color: pin.activeFocus ? root.needle : "#B9B4AA"
                            Rectangle { anchors { left: parent.left; right: parent.right; bottom: parent.bottom } height: 2; radius: 1; color: "#9D988E"; opacity: 0.6 } }
                        onAccepted: root.signIn()
                        Keys.onUpPressed: root.pickUser(-1); Keys.onDownPressed: root.pickUser(1)
                    }
                    // stepper-style buttons from the landing page
                    Repeater { model: users.count > 1 ? ["‹", "›"] : []
                        AbstractButton { implicitWidth: 48; implicitHeight: 48; onClicked: root.pickUser(index ? 1 : -1); Accessible.name: index ? "Next profile" : "Previous profile"
                            contentItem: Text { text: modelData; font.pixelSize: 24; color: root.ink; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                            background: Rectangle { radius: 12; gradient: Gradient { GradientStop { position: 0; color: "#F6F4EF" } GradientStop { position: 1; color: "#D2CEC5" } }
                                Rectangle { anchors.fill: parent; anchors.topMargin: 2; z: -1; radius: 12; color: "#9D988E" } } } }
                    AbstractButton { id: go; implicitWidth: 120; implicitHeight: 48; onClicked: root.signIn(); Accessible.name: "Sign in"
                        contentItem: Text { text: "Sign in"; font.family: root.face; font.weight: Font.Bold; font.pixelSize: 16; color: "#FFF6E3"; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
                        background: Rectangle { radius: 12; color: go.down ? "#B92E18" : root.needle
                            Rectangle { anchors.fill: parent; anchors.topMargin: 2; z: -1; radius: 12; color: "#8E2412" } } }
                }
                Text { id: msg; text: ""; color: root.needle; font.family: root.face; font.weight: Font.DemiBold; font.pixelSize: 14; Layout.topMargin: 4 }
            }
        }
    }

    // power, bottom right
    Row {
        anchors { right: parent.right; bottom: parent.bottom; margins: 36 } spacing: 22
        Repeater { model: [["Restart", 0], ["Shut down", 1]]
            Text { text: modelData[0]; font.family: root.face; font.weight: Font.DemiBold; font.pixelSize: 15; color: root.ink2
                MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: modelData[1] ? sddm.powerOff() : sddm.reboot() } } }
    }

    // ---------- the start-up's last picture, zoomed through at the start ----------
    Rectangle {
        id: intro
        property real zoom: 1
        anchors.fill: parent; color: "#0B0806"; z: 50
        Image { id: last; anchors.fill: parent; source: "boot-last.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true
            transform: Scale { origin.x: last.width / 2; origin.y: last.height * 0.40; xScale: intro.zoom; yScale: intro.zoom } }
    }

    // ---------- signed in: the medallion comes back, the needle swings, "Welcome" ----------
    Rectangle {
        id: hello
        anchors.fill: parent; color: "#0B0806"; z: 60
        opacity: root.welcome ? 1 : 0; visible: opacity > 0
        Behavior on opacity { NumberAnimation { duration: 450; easing.type: Easing.OutQuad } }
        Item {
            id: medal; width: 300; height: 300; anchors.centerIn: parent; anchors.verticalCenterOffset: -60
            scale: root.welcome ? 1 : 0.7
            Behavior on scale { NumberAnimation { duration: 650; easing.type: Easing.OutBack } }
            Image { anchors.fill: parent; source: "medallion-face.png"; smooth: true; mipmap: true }
            // the red needle swings from the bottom left round to its place, with a small overshoot
            Rectangle {
                width: 74; height: 7; radius: 3.5; color: root.needle
                x: medal.width / 2; y: medal.height / 2 - height / 2
                transform: Rotation { origin.x: 0; origin.y: 3.5; angle: root.welcome ? -31 : 145
                    Behavior on angle { NumberAnimation { duration: 800; easing.type: Easing.OutBack; easing.overshoot: 1.6 } } }
            }
            Rectangle { width: 26; height: 26; radius: 13; anchors.centerIn: parent
                gradient: Gradient { GradientStop { position: 0; color: "#FFE7A8" } GradientStop { position: 1; color: "#B26E1E" } } }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.top: medal.bottom; anchors.topMargin: 36
            text: "Welcome" + ((root.realName || root.userName) ? ", " + (root.realName || root.userName).split(" ")[0] : "")
            font.family: root.face; font.weight: Font.Bold; font.pixelSize: 30; color: "#FBF0D7"
            opacity: root.welcome ? 1 : 0; Behavior on opacity { SequentialAnimation { PauseAnimation { duration: 350 } NumberAnimation { duration: 400 } } } }
    }

    Connections { target: sddm
        function onLoginSucceeded() { root.welcome = true }
        function onLoginFailed() { msg.text = "That PIN or password is not right. Try again."; lampTxt.text = "Ready"; pin.text = ""; pin.forceActiveFocus() } }
}
