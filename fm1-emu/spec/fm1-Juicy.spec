# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Juicy.webp

Name: fm1-Juicy
Version: 0.1
Release: 1%{?dist}
Summary: A groovebox for jamming, made easy to pick up: drums, bass, an arpeggiator that follows the pad's chords, a pad and a lead, in patterns and a chain. Pick a key and the keys light up what fits; grooves, chord progressions and a demo song get you started. Undo, live recording, a mixer per pattern.
License: GPL-3.0
URL: https://github.com/DanielGilbert/Juicy
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/juicy-0.1.fwsc

%description
A groovebox for jamming, made easy to pick up: drums, bass, an arpeggiator that follows the pad's chords, a pad and a lead, in patterns and a chain. Pick a key and the keys light up what fits; grooves, chord progressions and a demo song get you started. Undo, live recording, a mixer per pattern.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1