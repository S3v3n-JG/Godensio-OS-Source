// Shown while an app opens: the Godensio OS medallion with its needle sweeping round the dial.
import QtQuick
import QtQuick.Window

Window {
    id: win
    width: 220; height: 220
    x: (Screen.width - width) / 2; y: (Screen.height - height) / 2 - 40
    visible: true; color: "transparent"; title: "Opening"
    flags: Qt.SplashScreen | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.WindowDoesNotAcceptFocus

    Item {
        id: medal; anchors.centerIn: parent; width: 180; height: 180
        opacity: 0; scale: 0.8
        Image { anchors.fill: parent; source: "file:///usr/share/godensio/branding/medallion-face.png"; smooth: true; mipmap: true }
        Rectangle {
            width: 46; height: 5; radius: 2.5; color: "#E23B21"
            x: medal.width / 2; y: medal.height / 2 - 2.5
            transform: Rotation { id: needle; origin.x: 0; origin.y: 2.5; angle: -90 }
        }
        Rectangle { width: 16; height: 16; radius: 8; anchors.centerIn: parent
            gradient: Gradient { GradientStop { position: 0; color: "#FFE7A8" } GradientStop { position: 1; color: "#B26E1E" } } }
    }
    ParallelAnimation {
        running: true
        NumberAnimation { target: medal; property: "opacity"; to: 1; duration: 220 }
        NumberAnimation { target: medal; property: "scale"; to: 1; duration: 320; easing.type: Easing.OutBack }
    }
    RotationAnimation { target: needle; property: "angle"; from: -90; to: 270; duration: 1100; loops: Animation.Infinite; running: true; easing.type: Easing.InOutCubic }
    // close once the app has had time to appear
    SequentialAnimation {
        running: true
        PauseAnimation { duration: Number(Qt.application.arguments[Qt.application.arguments.length - 1]) > 0 ? Number(Qt.application.arguments[Qt.application.arguments.length - 1]) : 2400 }
        ParallelAnimation {
            NumberAnimation { target: medal; property: "opacity"; to: 0; duration: 260 }
            NumberAnimation { target: medal; property: "scale"; to: 1.15; duration: 260 }
        }
        ScriptAction { script: Qt.quit() }
    }
}
