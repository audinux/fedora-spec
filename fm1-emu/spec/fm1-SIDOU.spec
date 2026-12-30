# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SIDOU.webp

Name: fm1-SIDOU
Version: 2.5.0
Release: 1%{?dist}
Summary: Turns the FM-1 into a C64 SID machine: two SIDs, a GoatTracker 2 tracker-sequencer with swing, Euclid, ratchets, punch pads and drums over bass, .sid playback, PSID and RSID to song and sounds, LAB, DAW parts and chords, AI songs and sounds, Bluetooth and USB keyboards, ASID out, Live Link.
License: GPL-3.0
URL: https://github.com/dsablic/sidou
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sidou-2.5.0.fwsc

%description
Turns the FM-1 into a C64 SID machine: two SIDs, a GoatTracker 2 tracker-sequencer with swing, Euclid, ratchets, punch pads and drums over bass, .sid playback, PSID and RSID to song and sounds, LAB, DAW parts and chords, AI songs and sounds, Bluetooth and USB keyboards, ASID out, Live Link.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5.0-1
- update to Wed Dec 30 2026-1