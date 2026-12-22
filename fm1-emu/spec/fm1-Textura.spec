# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Textura.webp

Name: fm1-Textura
Version: 0.3.7
Release: 1%{?dist}
Summary: A foley machine for ambient music: rain, streams, fire, sand and stones, ice, wood, wind, thunder, insects and birds, computed live from physical models, no samples. Four lanes play at once, then a compressor, drive, filter, grain delay and reverb shape them.
License: GPL-3.0
URL: https://github.com/leonardoMirabal/textura
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/textura-0.3.7.fwsc

%description
A foley machine for ambient music: rain, streams, fire, sand and stones, ice, wood, wind, thunder, insects and birds, computed live from physical models, no samples. Four lanes play at once, then a compressor, drive, filter, grain delay and reverb shape them.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.7-1
- update to Tue Dec 22 2026-1