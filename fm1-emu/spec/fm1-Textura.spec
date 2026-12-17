# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Textura.webp

Name: fm1-Textura
Version: 0.3.3
Release: 1%{?dist}
Summary: A physical modelling synthesizer for the sounds of nature: rain, streams, fire, sand and stones, ice, wood, wind, thunder, insects and birds, each computed live, no samples. Four lanes play at once; the keys set how many and how active. Compressor, drive, filter, grain delay, reverb.
License: GPL-3.0
URL: https://github.com/leonardoMirabal/textura
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/textura-0.3.3.fwsc

%description
A physical modelling synthesizer for the sounds of nature: rain, streams, fire, sand and stones, ice, wood, wind, thunder, insects and birds, each computed live, no samples. Four lanes play at once; the keys set how many and how active. Compressor, drive, filter, grain delay, reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.3-1
- update to Thu Dec 17 2026-1