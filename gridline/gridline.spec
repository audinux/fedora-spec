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

%files
%doc README.md CHANGELOG.md
%license LICENSE
%{_bindir}/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.8.0-1
- update to 0.8.0-1

* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.9-1
- Initial version of the spec
