"""Microsoft Store package: python tools/msix.py [dist/OnyxIO.exe] -> dist/OnyxIO.msix (unsigned, the Store signs it).
Local test without signing (developer mode on): python tools/msix.py --register  -> installs the folder dist/msix.
Needs makeappx.exe from the Windows SDK (on GitHub's windows runners)."""
import glob, re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image

# Partner Center -> the app -> Product identity
NAME, PUBLISHER, PUBLISHER_NAME = 'Mpchi.OnyxIO', 'CN=D9AE7EB9-A52F-4CCD-BB44-CBFE39029996', 'Möpchi'

ROOT = Path(__file__).resolve().parent.parent
VERSION = re.search(r"^VERSION = '([\d.]+)'", (ROOT / 'deck.py').read_text('utf-8'), re.M)[1]
args = [a for a in sys.argv[1:] if a != '--register']
exe = Path(args[0] if args else ROOT / 'dist' / 'OnyxIO.exe')
out = exe.parent / 'msix'
shutil.rmtree(out, ignore_errors=True)
(out / 'Assets').mkdir(parents=True)
shutil.copy(exe, out / 'OnyxIO.exe')

icon = Image.open(ROOT / 'icon.ico')  # Pillow opens the largest frame
icon.load()
for name, size in {'StoreLogo': 50, 'Square44x44Logo': 44, 'Square150x150Logo': 150}.items():
    icon.convert('RGBA').resize((size, size), Image.LANCZOS).save(out / 'Assets' / f'{name}.png')

(out / 'AppxManifest.xml').write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
  xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
  xmlns:uap10="http://schemas.microsoft.com/appx/manifest/uap/windows10/10"
  xmlns:desktop="http://schemas.microsoft.com/appx/manifest/desktop/windows10"
  xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
  IgnorableNamespaces="uap uap10 desktop rescap">
  <Identity Name="{NAME}" Publisher="{PUBLISHER}" Version="{VERSION}.0" ProcessorArchitecture="x64"/>
  <Properties>
    <DisplayName>OnyxIO</DisplayName>
    <PublisherDisplayName>{PUBLISHER_NAME}</PublisherDisplayName>
    <Logo>Assets\\StoreLogo.png</Logo>
  </Properties>
  <Dependencies>
    <TargetDeviceFamily Name="Windows.Desktop" MinVersion="10.0.19041.0" MaxVersionTested="10.0.26100.0"/>
  </Dependencies>
  <Resources><Resource Language="en-us"/><Resource Language="de-de"/></Resources>
  <Applications>
    <Application Id="OnyxIO" Executable="OnyxIO.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements DisplayName="OnyxIO" Description="Open alternative to IO Center for be quiet! keyboards"
        BackgroundColor="transparent" Square150x150Logo="Assets\\Square150x150Logo.png" Square44x44Logo="Assets\\Square44x44Logo.png"/>
      <Extensions>
        <desktop:Extension Category="windows.startupTask" Executable="OnyxIO.exe" EntryPoint="Windows.FullTrustApplication"
          uap10:Parameters="--min">
          <desktop:StartupTask TaskId="OnyxIO" Enabled="false" DisplayName="OnyxIO"/>
        </desktop:Extension>
      </Extensions>
    </Application>
  </Applications>
  <Capabilities><rescap:Capability Name="runFullTrust"/></Capabilities>
</Package>
''', 'utf-8')

if '--register' in sys.argv:
    subprocess.run(['powershell', '-NoProfile', '-Command', f"Add-AppxPackage -Register '{out / 'AppxManifest.xml'}'"], check=True)
else:
    makeappx = sorted(glob.glob(r'C:\Program Files (x86)\Windows Kits\10\bin\10.*\x64\makeappx.exe'))[-1]
    subprocess.run([makeappx, 'pack', '/o', '/d', str(out), '/p', str(exe.with_suffix('.msix'))], check=True)
