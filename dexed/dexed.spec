# Status: active
# Tag: Jack, Alsa, FM
# Type: Plugin, Standalone, VST3, CLAP
# Category: Synthesizer

Name: dexed
Version: 1.1.1
Release: 4%{?dist}
Summary: DX7 FM multi plaform/multi format plugin
License: GPL-3.0-or-later
URL: https://github.com/asb2m10/dexed
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./dexed-source.sh <TAG>
#        ./dexed-source.sh v1.1.1

Source0: dexed.tar.gz
Source1: dexed-icon-250.png
Source2: dexed-icon.svg
Source3: dexed-source.sh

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
BuildRequires: libcurl-devel
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: mesa-libGL-devel
BuildRequires: libXcursor-devel
BuildRequires: gtk3-devel
BuildRequires: desktop-file-utils

Requires: license-%{name}

%description
Dexed is a multi platform, multi format plugin synth that is closely modeled on the Yamaha DX7.
Under the hood it uses music-synthesizer-for-android for the synth engine and JUCE as an
application/plugin wrapper.

The goal of this project is to be a tool/companion for the original DX7. Sound engine with
'float' value parameters, different waveform à la TX81z would be great but anything that
goes beyond the DX7 should and will be a fork of this project. This is to keep the
compatibility with the original machine.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n dexed

%build

%cmake
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
cp -ra %{__cmake_builddir}/source/Dexed_artefacts/Standalone/* %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/source/Dexed_artefacts/VST3/* %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra %{__cmake_builddir}/source/Dexed_artefacts/CLAP/* %{buildroot}/%{_libdir}/clap/

install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
install -m 644 %{SOURCE1} %{buildroot}/%{_datadir}/pixmaps/%{name}.png

install -m 755 -d %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
install -m 644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

install -m 755 -d %{buildroot}/%{_datadir}/applications/

cat > %{buildroot}%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Encoding=UTF-8
Name=Dexed
Exec=Dexed
Icon=dexed
Comment=Synth that is closely modeled on the Yamaha DX7
Terminal=false
Type=Application
Categories=AudioVideo;Audio;Music;
EOF

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%{_bindir}/*
%{_datadir}/applications/*
%{_datadir}/pixmaps/*
%{_datadir}/icons/*

%files -n license-%{name}
%doc README.md
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Fri Nov 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-4
- update to 1.1.1-4

* Sat Oct 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-4
- update to 1.1.0-4

* Mon Jun 15 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1a-4
- update to 1.0.1a-4 - add a svg icon

* Thu May 14 2026 Sean Champ <spchamp@users.noreply.github.com> - 1.0.1a-3
- update to 1.0.1a-3 - install application icon, desktop file

* Sun Mar 15 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1a-2
- update to 1.0.1a-2

* Sun Nov 30 2025 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-2
- update to 1.0.1-2

* Sun Nov 16 2025 Yann Collette <ycollette.nospam@free.fr> - 0.9.9-2
- update to 0.9.9-2

* Fri Aug 29 2025 Yann Collette <ycollette.nospam@free.fr> - 0.9.8-2
- update to 0.9.8-2 - remove unused dep

* Wed Oct 09 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.8-1
- update to 0.9.8-1

* Sat Jul 13 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.7-1
- update to 0.9.7-1

* Sat Jun 22 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.6-1
- Initial spec file
