# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-AISLING.webp

Name: fm1-AISLING
Version: 1.12
Release: 1%{?dist}
Summary: Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.12: Japanese music, with a koto, a shamisen, a taiko and the Engawa pack, beside the Turkish (Bosphorus) and Punjabi (Mela) of 1.11. And SESH: several FM-1s play together as a…
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aisling-1.12.fwsc

%description
Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.12: Japanese music, with a koto, a shamisen, a taiko and the Engawa pack, beside the Turkish (Bosphorus) and Punjabi (Mela) of 1.11. And SESH: several FM-1s play together as a…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.12-1
- update to Sun Dec 27 2026-1