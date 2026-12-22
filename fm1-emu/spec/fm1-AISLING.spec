# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-AISLING.webp

Name: fm1-AISLING
Version: 1.11.1
Release: 1%{?dist}
Summary: Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.11: three traditions. Turkish, with a darbuka, the makams, a bar of nine and the Bosphorus pack; and Punjabi, with a dhol, a tumbi and the Mela pack. And SESH: several FM-1s play…
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aisling-1.11.1.fwsc

%description
Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.11: three traditions. Turkish, with a darbuka, the makams, a bar of nine and the Bosphorus pack; and Punjabi, with a dhol, a tumbi and the Mela pack. And SESH: several FM-1s play…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 1.11.1-1
- update to Tue Dec 22 2026-1