# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KickSide_SideKick.webp

Name: fm1-KickSide_SideKick
Version: 1.0.2
Release: 1%{?dist}
Summary: Play-along firmware: the band plays drums, bass, harmony and melody, you mute one layer and the screen shows what to play. Also THEORY PLAYGROUND, six hands-on music theory nuggets, a SIMPLE SYNTH with presets, and your own songs over USB.
License: GPL-3.0
URL: https://github.com/kjs4discovery/kicksidesidekick/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kicksidesidekick-1.0.2.fwsc

%description
Play-along firmware: the band plays drums, bass, harmony and melody, you mute one layer and the screen shows what to play. Also THEORY PLAYGROUND, six hands-on music theory nuggets, a SIMPLE SYNTH with presets, and your own songs over USB.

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