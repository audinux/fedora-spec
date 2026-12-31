# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dragonfly.webp

Name: fm1-Dragonfly
Version: 1.0.0
Release: 1%{?dist}
Summary: Generate techno and tech house bass lines in key with a mono synth and a 16-step sequencer. Pair 32 synth presets with 32 patterns, shape density and swing as you play, then edit notes, chance, ratchets and filter cutoff on the piano roll.
License: MPL-2.0
URL: https://github.com/GMK101/Dragonfly-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dragonfly-1.0.0.fwsc

%description
Generate techno and tech house bass lines in key with a mono synth and a 16-step sequencer. Pair 32 synth presets with 32 patterns, shape density and swing as you play, then edit notes, chance, ratchets and filter cutoff on the piano roll.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Thu Dec 31 2026-1