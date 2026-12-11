# Status: active
# Tag: Effect
# Type: LV2
# Category: Effect

Name: qlim
Version: 2.3.0
Release: 1%{?dist}
Summary: Live clip launcher
License: GPL-3.0-or-later
URL: https://github.com/GeorgeArtAcc/Q-LiM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/GeorgeArtAcc/Q-LiM/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: make
BuildRequires: sdl2-compat-devel
BuildRequires: SDL2_ttf-devel
BuildRequires: portaudio-devel
BuildRequires: libsndfile-devel
BuildRequires: rtmidi-devel
BuildRequires: pkgconfig(jack)
BuildRequires: desktop-file-utils

Requires: dejavu-sans-fonts

%description
Q-LiM is a live clip launcher. You put audio clips into a grid of channels x and start, stop,
loop and mix them live. The workflow is close to the session view of Ableton Live or Bitwig,
but Q-LiM is small, fast and free software.

%prep
%autosetup -n Q-LiM-%{version}

sed -i -e "s/sdl2 /sdl2-compat /g" Makefile.linux
%build

%set_build_flags
export QLIM_EXTRA_CFLAGS="$CFLAGS"

%make_build -f Makefile.linux

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 qlim %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
install -m 644 assets/icons/qlim.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/16x16/apps/
install -m 644 assets/icons/qlim-16.png %{buildroot}/%{_datadir}/icons/hicolor/16x16/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/24x24/apps/
install -m 644 assets/icons/qlim-24.png %{buildroot}/%{_datadir}/icons/hicolor/24x24/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/32x32/apps/
install -m 644 assets/icons/qlim-32.png %{buildroot}/%{_datadir}/icons/hicolor/32x32/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/48x48/apps/
install -m 644 assets/icons/qlim-48.png %{buildroot}/%{_datadir}/icons/hicolor/48x48/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/64x64/apps/
install -m 644 assets/icons/qlim-64.png %{buildroot}/%{_datadir}/icons/hicolor/64x64/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/128x128/apps/
install -m 644 assets/icons/qlim-128.png %{buildroot}/%{_datadir}/icons/hicolor/128x128/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/
install -m 644 assets/icons/qlim-256.png %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/512x512/apps/
install -m 644 assets/icons/qlim-512.png %{buildroot}/%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/

cat > %{buildroot}/%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{name}
Exec=%{name}
Icon=%{name}
Comment=Live clip launcher
Terminal=false
Type=Application
Categories=AudioVideo;Audio;Music;
EOF

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/%{name}.desktop

%files
%doc README.md CHANGELOG.md THIRD_PARTY.md
%license LICENSE
%{_bindir}/*
%{_datadir}/icons/hicolor/scalable/apps/
%{_datadir}/icons/hicolor/16x16/apps/
%{_datadir}/icons/hicolor/24x24/apps/
%{_datadir}/icons/hicolor/32x32/apps/
%{_datadir}/icons/hicolor/48x48/apps/
%{_datadir}/icons/hicolor/64x64/apps/
%{_datadir}/icons/hicolor/128x128/apps/
%{_datadir}/icons/hicolor/256x256/apps/
%{_datadir}/icons/hicolor/512x512/apps/
%{_datadir}/applications/*

%changelog
* Fri Dec 11 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.0-1
- initial version of the spec
