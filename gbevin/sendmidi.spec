# Status: active
# Tag: Alsa, MIDI
# Type: Standalone
# Category: MIDI, Tool

Name: sendmidi
Version: 1.4.5
Release: 3%{?dist}
Summary: A command line tool to send MIDI event
License: GPL-3.0-only
URL: https://github.com/gbevin/SendMIDI
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: %{url}/archive/%{version}.tar.gz#/SendMIDI-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: make
BuildRequires: libX11-devel
BuildRequires: xcb-util-cursor-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: cairo-devel
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: xcb-util-devel
BuildRequires: libcurl-devel
BuildRequires: alsa-lib-devel
BuildRequires: libatomic

%description
Multi-platform command-line tool making it very easy to quickly
send MIDI messages to MIDI devices from your computer.

%prep
%autosetup -n SendMIDI-%{version}

%build

cd Builds/LinuxMakefile

%make_build STRIP=true CPPFLAGS="%{optflags}"

%install

cd Builds/LinuxMakefile

install -m 755 -d %{buildroot}%{_bindir}/
install -m 755 -p build/sendmidi %{buildroot}/%{_bindir}/

%files
%doc README.md
%license COPYING.md
%{_bindir}/*

%changelog
* Sat Dec 05 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.5-3
- update to 1.4.5-3

* Mon Sep 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.4-3
- update to 1.4.4-3

* Sun Jul 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.3-3
- update to 1.4.3-3

* Sat Jul 18 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.2-3
- update to 1.4.2-3

* Mon Jul 13 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.1-3
- update to 1.4.1-3

* Fri Jul 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-3
- update to 1.4.0-3

* Fri Apr 12 2024 Yann Collette <ycollette.nospam@free.fr> - 1.3.1-3
- update to 1.3.1-3

* Wed Apr 10 2024 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-3
- update to 1.3.0-3

* Wed Mar 29 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-3
- update to 1.2.1-3

* Thu Jan 19 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-3
- update to 1.2.0-3

* Sun Feb 20 2022 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-3
- update to 1.1.0-3

* Sat Jan 2 2021 Yann Collette <ycollette.nospam@free.fr> - 1.0.15-3
- update to 1.0.5-3

* Sun Oct 4 2020 Yann Collette <ycollette.nospam@free.fr> - 1.0.14-3
- fix debug + install

* Thu Jul 16 2020 Yann Collette <ycollette.nospam@free.fr> - 1.0.14-2
- fix permission

* Thu Jul 16 2020 Yann Collette <ycollette.nospam@free.fr> - 1.0.14-1
- Initial spec file
