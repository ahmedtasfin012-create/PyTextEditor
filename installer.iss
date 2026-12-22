[Setup]
AppName=PyText Editor
AppVersion=1.0.0
DefaultDirName={localappdata}\Programs\PyText Editor
DefaultGroupName=PyText Editor
OutputDir=installer_output
OutputBaseFilename=PyTextEditor_Setup
SetupIconFile=pytext.ico
UninstallDisplayIcon={app}\PyTextEditor.exe
PrivilegesRequired=lowest
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "dist\PyTextEditor.exe"; DestDir: "{app}"; Flags: ignoreversion

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"

[Icons]
Name: "{group}\PyText Editor"; Filename: "{app}\PyTextEditor.exe"
Name: "{autodesktop}\PyText Editor"; Filename: "{app}\PyTextEditor.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\PyTextEditor.exe"; Description: "Launch PyText Editor"; Flags: nowait postinstall skipifsilent