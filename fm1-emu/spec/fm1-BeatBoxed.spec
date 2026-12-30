# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BeatBoxed.webp

Name: fm1-BeatBoxed
Version: 2.1
Release: 1%{?dist}
Summary: A rhythm game: notes fall onto a drawn FM-1 in your browser, and you play them on its keys and knobs. 18 full-band tracks, classics remade as dubstep, trap, synthwave and more. Miss a run and the band thins out. This firmware makes the FM-1 the game's controller.
License: GPL-3.0
URL: https://github.com/MadMooneyham/BeatBoxed/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/beatboxed-1.2.fwsc

%description
A rhythm game: notes fall onto a drawn FM-1 in your browser, and you play them on its keys and knobs. 18 full-band tracks, classics remade as dubstep, trap, synthwave and more. Miss a run and the band thins out. This firmware makes the FM-1 the game's controller.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1-1
- update to Wed Dec 30 2026-1