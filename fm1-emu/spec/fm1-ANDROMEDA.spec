# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-ANDROMEDA.webp

Name: fm1-ANDROMEDA
Version: 1.8.2
Release: 1.an3.r9%{?dist}
Summary: Ambient music that writes itself. Pick one of 13 moods and ALIGN builds a whole 4-track piece, always in key; AUTO keeps it growing from your own notes. A three-head SPACE TAPE echo with spring, SKY macros with ECLIPSE, and visions drawn live from the sound: cymatics, harmonograph, attractor, orrery
License: GPL-3.0
URL: https://github.com/drophlex/ANDROMEDAFM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/andromeda-1.8.2-an3-r9.fwsc

%description
Ambient music that writes itself. Pick one of 13 moods and ALIGN builds a whole 4-track piece, always in key; AUTO keeps it growing from your own notes. A three-head SPACE TAPE echo with spring, SKY macros with ECLIPSE, and visions drawn live from the sound: cymatics, harmonograph, attractor, orrery

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.an3.r9
- update to Thu Dec 17 2026-1