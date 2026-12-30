# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Astra.webp

Name: fm1-Astra
Version: 0.1
Release: 1%{?dist}
Summary: Your birth chart as an FM synth: the FM-1 works out the planets itself, casts your chart, and the aspects between today's sky and your chart wire ten FM operators, one per planet. Four voices, a horoscope you can read on the screen, a sky you can run at five years a second, chorus, echo, reverb…
License: GPL-3.0
URL: https://github.com/MichaelAPerry/ASTRA-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/astra-0.1.fwsc

%description
Your birth chart as an FM synth: the FM-1 works out the planets itself, casts your chart, and the aspects between today's sky and your chart wire ten FM operators, one per planet. Four voices, a horoscope you can read on the screen, a sky you can run at five years a second, chorus, echo, reverb…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1