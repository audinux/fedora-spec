# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MTvave-32.webp

Name: fm1-MTvave-32
Version: 1.0.1
Release: 1%{?dist}
Summary: An MT-32-flavoured sound module for DOS games. Pick Roland MT-32 in the game, play it from DOSBox or a real PC with an MPU-401, and hear the music on six-operator FM with a sampled drum kit, the MT-32's reverb modes, the game's own custom sounds and its messages on the screen.
License: MIT
URL: https://github.com/dani-the-alien/MTvave-32
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mtvave32-1.0.1.fwsc

%description
An MT-32-flavoured sound module for DOS games. Pick Roland MT-32 in the game, play it from DOSBox or a real PC with an MPU-401, and hear the music on six-operator FM with a sampled drum kit, the MT-32's reverb modes, the game's own custom sounds and its messages on the screen.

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