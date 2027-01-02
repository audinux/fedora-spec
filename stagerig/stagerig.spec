# Status: active
# Tag: Jack, Alsa, Distortion
# Type: Plugin, Standalone, VST3
# Category: Effect

Name: stagerig
Version: 0.1.230
Release: 1%{?dist}
Summary: A live-performance plugin host for Linux
License: GPL-2.0-or-later
URL: https://github.com/dguedry/stagerig
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./stagerig-source.sh <TAG>
#        ./stagerig-source.sh v0.1.230

Source0: stagerig.tar.gz
Source1: stagerig-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: cairo-devel
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel
BuildRequires: libX11-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: xcb-util-devel
BuildRequires: libXrandr-devel
BuildRequires: xcb-util-cursor-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: libXinerama-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libXcursor-devel
BuildRequires: libcurl-devel
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: gtk3-devel
BuildRequires: ladspa-devel
BuildRequires: libatomic
BuildRequires: desktop-file-utils

%description
Performer exists because the live hosts keyboard players rely on -- MainStage, Gig Performer, Cantabile,
Camelot -- have no Linux version. It hosts VST3, LV2 and LADSPA plugins natively, and Windows VST3s
bridged with yabridge work like any other plugin.
- A program per sound, 128 per keyboard, selected by MIDI Program Change while you play. Upper and Lower
  manuals change independently. Group them by kind -- organs, strings, brass -- to find things quickly.
- Splits and layers with per-slot key range, velocity range, velocity curve, transpose, gain and pan.
- Insert effects per instrument and per program.
- MIDI learn for any plugin parameter, with suggested mappings from parameter names and reusable
  per-plugin templates.
- Every plugin in its own process. A plugin that crashes or hangs takes only itself down; the rest of
  the rig plays on.
- Built for low latency: a native PipeWire/JACK client, 128-sample blocks by default, parallel plugin
  loading, and a late-block counter you can watch.
- A global tempo with tap tempo, so tempo-synced delays and arpeggiators have something to sync to.
  Tap it in the toolbar or from a footswitch.
- An on-screen keyboard for building a set without a controller attached.
- Tablet control -- the whole plugin, not a remote control for it. A built-in web app changes programs
  from a music stand, and opens any loaded plugin's own interface on the tablet, laptop or phone: the real
  editor, mirrored and fully interactive, so you can reach a Kontakt library's every page or a B-3X's
  drawbars without walking back to the computer. Nothing to install -- scan the code or type a short one,
  and add it to the home screen if you like.
  Performer can serve its own wifi network when the venue has none.

Obsoletes: linux-performer
Provides: linux-performer = %{version}-%{release}

%prep
%autosetup -n %{name}

%build

%cmake
%cmake_build

%install

%cmake_install

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/io.github.dguedry.StageRig.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/io.github.dguedry.StageRig.desktop

%files
%doc README.md docs/*
%license LICENSE
%{_bindir}/*
%{_datadir}/applications/*
%{_datadir}/metainfo/*
%{_datadir}/icons/hicolor/scalable/apps/*
%{_datadir}/icons/hicolor/16x16/apps/*
%{_datadir}/icons/hicolor/24x24/apps/*
%{_datadir}/icons/hicolor/32x32/apps/*
%{_datadir}/icons/hicolor/48x48/apps/*
%{_datadir}/icons/hicolor/64x64/apps/*
%{_datadir}/icons/hicolor/128x128/apps/*
%{_datadir}/icons/hicolor/256x256/apps/*
%{_datadir}/icons/hicolor/512x512/apps/*
%{_datadir}/stagerig/phrases/Comping/*
%{_datadir}/stagerig/phrases/Drums/*
%{_datadir}/stagerig/phrases/Licks/*
%{_datadir}/stagerig/notation/*
%{_udevrulesdir}/70-stagerig-komplete-kontrol.rules
%{_udevrulesdir}/70-stagerig-processor-awake.rules
%{_mandir}/man1/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.1.230-1
- update to 0.1.230-1

* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.220-1
- update to 0.1.220-1

* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.216-1
- update to 0.1.216-1

* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.214-1
- update to 0.1.214-1

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.207-1
- update to 0.1.207-1

* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.199-1
- update to 0.1.199-1

* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.193-1
- update to 0.1.193-1

* Fri Dec 18 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.187-1
- update to 0.1.187-1

* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.182-1
- update to 0.1.182-1

* Tue Dec 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.174-1
- update to 0.1.174-1

* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.168-1
- update to 0.1.168-1

* Sat Dec 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.160-1
- update to 0.1.160-1

* Fri Dec 11 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.158-1
- update to 0.1.158-1

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.154-1
- update to 0.1.154-1

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.151-1
- update to 0.1.151-1

* Mon Dec 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.150-1
- update to 0.1.150-1

* Sun Dec 06 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.147-1
- update to 0.1.147-1

* Sat Dec 05 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.143-1
- update to 0.1.143-1

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.137-1
- update to 0.1.137-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.131-1
- update to 0.1.131-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.130-1
- update to 0.1.130-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.129-1
- update to 0.1.129-1

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.123-1
- update to 0.1.123-1

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.120-1
- update to 0.1.120-1

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.119-1
- update to 0.1.119-1

* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.113-1
- update to 0.1.113-1

* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.112-1
- update to 0.1.112-1

* Sat Nov 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.107-1
- update to 0.1.107-1

* Fri Nov 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.105-1
- update to 0.1.105-1

* Thu Nov 26 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.103-1
- update to 0.1.103-1

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.100-1
- update to 0.1.100-1

* Tue Nov 24 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.99-1
- update to 0.1.99-1

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.98-1
- update to 0.1.98-1

* Sun Nov 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.96-1
- update to 0.1.96-1

* Thu Nov 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.95-1
- update to 0.1.95-1

* Wed Nov 11 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.92-1
- update to 0.1.92-1

* Tue Nov 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.91-1
- update to 0.1.91-1

* Sun Nov 08 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.90-1
- update to 0.1.90-1

* Wed Nov 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.88-1
- update to 0.1.88-1

* Sat Oct 31 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.87-1
- update to 0.1.87-1

* Fri Oct 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.86-1
- update to 0.1.86-1

* Wed Oct 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.85-1
- update to 0.1.85-1

* Sun Oct 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.83-1
- update to 0.1.83-1

* Tue Oct 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.78-1
- update to 0.1.78-1

* Mon Oct 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.75-1
- update to 0.1.75-1

* Sun Oct 18 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.55-1
- update to 0.1.55-1

* Sat Oct 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.54-1
- update to 0.1.54-1

* Fri Oct 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.48-1
- update to 0.1.48-1

* Mon Oct 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.47-1
- update to 0.1.47-1

* Fri Oct 09 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.45-1
- update to 0.1.45-1

* Wed Oct 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.43-1
- update to 0.1.43-1

* Mon Oct 05 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.41-1
- Initial spec file
