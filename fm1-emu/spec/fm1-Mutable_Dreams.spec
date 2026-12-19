# Status: active
# Tag: Firmware, Groove, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-Mutable_Dreams
Version: 2.5
Release: 1%{?dist}
Summary: A generative instrument after a small modular setup: six freely assignable tracks, 15 engines (selected Plaits, Rings and Elements algorithms and voices of its own), 288 tones and 92 Biomes, 32-step phrases with live recording, chord journeys, a granular cloud and named User Banks. Plays and edits live in the browser.
License: GPL-3.0
URL: https://github.com/kidbee85-beep/mutable-dreams/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mutable-2.5.fwsc

%description
A generative instrument after a small modular setup: six freely assignable tracks, 15 engines (selected Plaits, Rings and Elements algorithms and voices of its own), 288 tones and 92 Biomes, 32-step phrases with live recording, chord journeys, a granular cloud and named User Banks. Plays and edits live in the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5-1
- update to Sat Dec 19 2026-1