# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ombak.webp

Name: fm1-Ombak
Version: 1.3
Release: 1%{?dist}
Summary: A shimmering bronze ensemble from Bali and Java that plays itself the moment you switch on. Touch a white key and gongs, drums and interlocking bells follow your melody; rest and it carries on. Eleven measured tunings, lively to meditative, and a sound-module mode for your DAW.
License: GPL-3.0
URL: https://github.com/MadMooneyham/Ombak/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ombak-1.3.fwsc

%description
A shimmering bronze ensemble from Bali and Java that plays itself the moment you switch on. Touch a white key and gongs, drums and interlocking bells follow your melody; rest and it carries on. Eleven measured tunings, lively to meditative, and a sound-module mode for your DAW.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Wed Dec 30 2026-1