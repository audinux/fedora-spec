# Status: active
# Tag: Editor, Audio, MIDI, Sequencer
# Type: Standalone
# Category: DAW, MIDI

Name: gridline
Version: 0.8.0
Release: 1%{?dist}
Summary: A free, open source music workstation built around the grid
License: GPL-3.0-or-later
URL: https://github.com/lolitemaultes/Gridline
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/lolitemaultes/Gridline/releases/download/v%{version}/Gridline-%{version}-source.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: SDL2-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: alsa-lib-devel
BuildRequires: rubberband-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: libXcursor-devel
BuildRequires: desktop-file-utils

%description
A free, open source music workstation built around the grid.
Channel rack, step sequencer, piano roll, playlist and mixer,
written from scratch in C++17 and built to run everywhere. 

%prep
%autosetup -n Gridline-%{version}

%build

%cmake -DGRIDLINE_BUILD_TESTS=OFF
%cmake_build

%install

%cmake_install

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}/%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/%{name}.desktop

%files
%doc README.md CHANGELOG.md
%license LICENSE
%{_bindir}/*
%{_datadir}/
%{_datadir}/applications/gridline.desktop
%{_datadir}/gridline/assets/brand/*
%{_datadir}/gridline/assets/demo/*
%{_datadir}/gridline/assets/fonts/*
%{_datadir}/gridline/assets/help/*
%{_datadir}/gridline/assets/hrir/*
%{_datadir}/gridline/assets/i18n/*
%{_datadir}/gridline/assets/icons/*
%{_datadir}/gridline/assets/linux/*
%{_datadir}/gridline/assets/midi/*
%{_datadir}/gridline/assets/scripts/*
%{_datadir}/gridline/assets/sounds/*
%{_datadir}/gridline/assets/templates/*
%{_datadir}/gridline/assets/wordmarks/*
%{_datadir}/gridline/licences/*
%{_datadir}/icons/hicolor/128x128/apps/gridline.png
%{_datadir}/icons/hicolor/16x16/apps/gridline.png
%{_datadir}/icons/hicolor/24x24/apps/gridline.png
%{_datadir}/icons/hicolor/256x256/apps/gridline.png
%{_datadir}/icons/hicolor/32x32/apps/gridline.png
%{_datadir}/icons/hicolor/48x48/apps/gridline.png
%{_datadir}/icons/hicolor/512x512/apps/gridline.png
%{_datadir}/icons/hicolor/64x64/apps/gridline.png
%{_datadir}/icons/hicolor/96x96/apps/gridline.png
%{_datadir}/icons/hicolor/scalable/apps/gridline.svg
%{_datadir}/metainfo/com.lolitemaultes.Gridline.metainfo.xml
%{_datadir}/mime/packages/gridline.xml

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.8.0-1
- update to 0.8.0-1

* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.9-1
- Initial version of the spec
