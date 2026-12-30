# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Trumpagotchi.webp

Name: fm1-Trumpagotchi
Version: 1.0.1
Release: 1%{?dist}
Summary: An unofficial parody virtual pet with a playable pentatonic keyboard. Feed, praise, clean up after and rest the pet. When he's happy, he joins your playing on bongos.
License: GPL-3.0
URL: https://github.com/adamcharleswilsonmusic-code/Trumpagotchi
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/trumpagotchi-1.0.1.fwsc

%description
An unofficial parody virtual pet with a playable pentatonic keyboard. Feed, praise, clean up after and rest the pet. When he's happy, he joins your playing on bongos.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1