# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-AISLING.webp

Name: fm1-AISLING
Version: 1.9.1
Release: 1%{?dist}
Summary: Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.9.1: a wind chime, with a sound pack of eight pieces built on it. And SESH: several FM-1s play together as a pub session band, one leading, the others following as fiddle…
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aisling-1.9.1.fwsc

%description
Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.9.1: a wind chime, with a sound pack of eight pieces built on it. And SESH: several FM-1s play together as a pub session band, one leading, the others following as fiddle…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9.1-1
- update to Thu Dec 17 2026-1