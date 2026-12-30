# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DFD_ACID_ENGINE_2.webp

Name: fm1-DFD_ACID_ENGINE_2
Version: 1.0.2
Release: 1%{?dist}
Summary: Two acid synths in conversation: press ARP and one plays in the gaps the other leaves. Every note is an asteroid that hits a planet on the beat. Turn cutoff and resonance, add drums, and chain four patterns into a song. 10 styles and 24 sounds.
License: GPL-3.0
URL: https://github.com/drophlex/DFD-ACID-ENGINE-2-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dfdacidengine2-1.0.2.fwsc

%description
Two acid synths in conversation: press ARP and one plays in the gaps the other leaves. Every note is an asteroid that hits a planet on the beat. Turn cutoff and resonance, add drums, and chain four patterns into a song. 10 styles and 24 sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1