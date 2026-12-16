import QtQuick
import calamares.slideshow 1.0

Presentation {
    id: presentation
    function nextSlide() { presentation.goToNextSlide() }
    Timer { interval: 6000; running: presentation.activatedInCalamares; repeat: true; onTriggered: nextSlide() }
    Repeater {
        model: [
            ["Welcome to Godensio", "Every Godensio desk comes preinstalled: Office, Email, Studio, Song Mastering, Video Editing, Teacher, Mix and Stream."],
            ["Updates on their own", "Godensio updates itself in the background and saves a snapshot first. You never need to reinstall."],
            ["Apps from everywhere", "Get apps from the Godensio Store, or double-click an Android .apk or a Windows .exe to install it."],
            ["Your profile stays here", "Your profile, files and settings are stored only on this computer. No online account is needed."]
        ]
        Slide {
            Rectangle { anchors.fill: parent; color: "#E3E0D8"
                Column { anchors.centerIn: parent; spacing: 16; width: parent.width * 0.7
                    Text { text: modelData[0]; font.family: "Archivo"; font.pixelSize: 36; font.weight: Font.ExtraBold; color: "#2B2620"; width: parent.width; wrapMode: Text.WordWrap }
                    Text { text: modelData[1]; font.family: "Archivo"; font.pixelSize: 18; color: "#5A5247"; width: parent.width; wrapMode: Text.WordWrap } } }
        }
    }
}
