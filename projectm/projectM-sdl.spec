# Status: active
# Tag: Tool, Video, Audio
# Type: Standalone
# Category: Tool

%global commit0 90f8fb0456c2c42c2424e43cade2c19173a802f4

Name: projectM-sdl-mao
Version: 0.0.1
Release: 1%{?dist}
Summary: Standalone application based on libSDL that turns your desktop audio into awesome visuals
License: GPL-3.0-or-later
URL: https://github.com/projectM-visualizer/frontend-sdl-cpp
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./projectm-sdl-source.sh <tag>
#        ./projectm-sdl-source.sh master

Source0: frontend-sdl-cpp.tar.gz
Source1: projectm-sdl-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: projectM-mao-devel
BuildRequires: SDL2-devel
BuildRequires: poco-devel
BuildRequires: freetype-devel
BuildRequires: boost-devel
BuildRequires: pkgconfig(jack)
BuildRequires: desktop-file-utils

%description
This is a reference implementation of an application that makes use of the projectM music visualization library.
It will listen to audio input and produce mesmerizing visuals. Some commands are supported.
This project is in a bit of a transition state and is in the process of being modernized. There are many rough edges at present.

%prep
%autosetup -n frontend-sdl-cpp

%build

%cmake -DENABLE_DESKTOP_ICON=ON \
       -DENABLE_GLES=OFF

%cmake_build

%install

%cmake_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files
%doc README.md
%license LICENSE.md
%{_bindir}/projectMSDL
%{_datadir}/applications/projectMSDL.desktop
%{_datadir}/icons/hicolor/128x128/apps/projectMSDL.png
%{_datadir}/icons/hicolor/16x16/apps/projectMSDL.png
%{_datadir}/icons/hicolor/256x256/apps/projectMSDL.png
%{_datadir}/icons/hicolor/32x32/apps/projectMSDL.png
%{_datadir}/icons/hicolor/48x48/apps/projectMSDL.png
%{_datadir}/icons/hicolor/64x64/apps/projectMSDL.png
%{_datadir}/icons/hicolor/72x72/apps/projectMSDL.png
%{_datadir}/icons/hicolor/96x96/apps/projectMSDL.png
%{_datadir}/icons/hicolor/scalable/apps/projectMSDL.svg
%{_datadir}/projectMSDL/projectMSDL.properties

%changelog
* Tue Dec 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-11
- Initial public release of the package
