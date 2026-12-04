# Status: active
# Tag: Video, Tool
# Type: Standalone
# Category: Tool
# Screenshot: vimix.png

Name: freej
Version: 2.1.0
Release: 1%{?dist}
Summary: Live Video Mixer
URL: https://github.com/dyne/FreeJ
ExclusiveArch: x86_64 aarch64
License: GPL-3.0-or-later

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/dyne/FreeJ/releases/download/v%{version}/freej-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: python3
BuildRequires: perl-interpreter
BuildRequires: libogg-devel
BuildRequires: libvorbis-devel
BuildRequires: libtheora-devel
BuildRequires: (ffmpeg-devel or ffmpeg-free-devel)
BuildRequires: pipewire-devel
BuildRequires: fftw-devel
BuildRequires: libsamplerate-devel
BuildRequires: liblo-devel
BuildRequires: libshout-devel
BuildRequires: cairo-devel
BuildRequires: SDL3-devel
BuildRequires: SDL3_ttf-devel
BuildRequires: SDL3_image-devel
BuildRequires: aalib-devel
BuildRequires: frei0r-devel
BuildRequires: slang-devel
BuildRequires: alsa-lib-devel
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel

Requires: frei0r-plugins

%description
FreeJ  is a  vision mixer:  a  digital instrument  for realtime  video
manipulation used  in the fields  of dance teather,  veejaying, online
streaming, medical visualisation and TV.

It runs a  video engine in which multiple layers  can be filtered thru
effect  chains  and then  mixed  together  with  images, movies,  live
cameras, particle generators, text scrollers and vector graphics.  All
the resulting video mix can be shown on a screen, encoded into a movie
and streamed live to the internet.

FreeJ can be controlled locally or remotely, also from multiple places
at the same time, using its ascii console interface; operations can be
scripted in  javascript and triggered  live via keyboard,  mouse, MIDI
controllers,  Joysticks,  OSC  clients,  Wiimotes and more devices.

%package devel
Summary: Headers for developing programs that will use freej
Requires: %{name} = %{version}-%{release}

%description devel
This package contains the headers that programmers will need to develop
applications which will use libraries from freej.

%prep
%autosetup -n %{name}-%{version}

%build

%cmake
%cmake_build

%install

%cmake_install

# cleanup

rm -f %{buildroot}/%{_datadir}/doc/%{name}/COPYING
rm -f %{buildroot}/%{_datadir}/doc/%{name}/README.OSX
rm -f %{buildroot}/%{_datadir}/doc/%{name}/INSTALL

%check
%ctest

%files
%doc README KNOWN-BUGS AUTHORS NEWS API USAGE TODO doc/*.md
%license COPYING
%{_bindir}/*
%{_libdir}/*.so.*
%{_mandir}/man1/*
%{_datadir}/doc/%{name}/scripts/*

%files devel
%{_libdir}/libfreej.so
%{_includedir}/freej.h
%{_includedir}/freej_plugin.h
%{_includedir}/freej/
%{_libdir}/pkgconfig/freej.pc

%changelog
* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to 2.1.0-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.2-1
- update to 2.0.2-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.1-1
- update to 2.0.1-1

* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- initial specfile
