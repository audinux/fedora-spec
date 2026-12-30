# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PING_OS-1.webp

Name: fm1-PING_OS-1
Version: 1.0.2
Release: 1%{?dist}
Summary: A rhythm synthesis groovebox: 69 synthesized drum and synth models (59 original), a deep sequencer with locks, ties, probability, cycles and ratchets, plus 23 chainable effects. A line generator writes in key; Autopilot evolves your tracks endlessly. Stutter, macros, snap-back controls, sampler…
License: MPL-2.0
URL: https://github.com/PINGAUDIO/PING-OS-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pingos1-1.0.2.fwsc

%description
A rhythm synthesis groovebox: 69 synthesized drum and synth models (59 original), a deep sequencer with locks, ties, probability, cycles and ratchets, plus 23 chainable effects. A line generator writes in key; Autopilot evolves your tracks endlessly. Stutter, macros, snap-back controls, sampler…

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