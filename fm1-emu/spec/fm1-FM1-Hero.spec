# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1-Hero.webp

Name: fm1-FM1-Hero
Version: 0.1.4
Release: 1%{?dist}
Summary: Falling-note MIDI piano trainer, rhythm game, and 6-voice 2-op FM synthesizer. Features Wait-for-Me melody practice, rhythm scoring with combos, separate Left and Right Hand modes, A-B section looping, key LED guidance, live recording, 16 built-in songs, and custom MIDI upload.
License: GPL-3.0
URL: https://github.com/mlwilki/FM1-Hero/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1hero-0.1.4.fwsc

%description
Falling-note MIDI piano trainer, rhythm game, and 6-voice 2-op FM synthesizer. Features Wait-for-Me melody practice, rhythm scoring with combos, separate Left and Right Hand modes, A-B section looping, key LED guidance, live recording, 16 built-in songs, and custom MIDI upload.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.4-1
- update to Wed Dec 30 2026-1