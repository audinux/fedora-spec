# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Simurgh.webp

Name: fm1-Simurgh
Version: 1.1.1
Release: 1%{?dist}
Summary: Indoor use only. Play thirty recorded bird calls and pick a flock of up to six. Watch each bird move with its song. Press SEQ for a journey through seven valleys, each with a melody that changes from dawn to moonlight. Tap the last black key for Drone, Song, Harp, Bells or Roam.
License: AGPL-3.0
URL: https://github.com/du-song/fm1-simurgh
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/simurgh-1.1.0.fwsc

%description
Indoor use only. Play thirty recorded bird calls and pick a flock of up to six. Watch each bird move with its song. Press SEQ for a journey through seven valleys, each with a melody that changes from dawn to moonlight. Tap the last black key for Drone, Song, Harp, Bells or Roam.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to Wed Dec 30 2026-1