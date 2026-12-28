# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Terykons.webp

Name: fm1-Terykons
Version: 1.11.0
Release: 1%{?dist}
Summary: Four synth tracks on all 24 Mutable Instruments Plaits engines and four drum tracks. A 64-step sequencer with parameter locks and songs, two scenes to morph between live, drive, filters, Beads' reverb and an echo. Ableton Link over USB or Wi-Fi, USB audio with every track on its own channel.
License: GPL-3.0
URL: https://github.com/gravkode/gravkode-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/terykons-1.11.0.fwsc

%description
Four synth tracks on all 24 Mutable Instruments Plaits engines and four drum tracks. A 64-step sequencer with parameter locks and songs, two scenes to morph between live, drive, filters, Beads' reverb and an echo. Ableton Link over USB or Wi-Fi, USB audio with every track on its own channel.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.11.0-1
- update to Mon Dec 28 2026-1