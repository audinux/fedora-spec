# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Amber_37.webp

Name: fm1-Amber_37
Version: 1.0.0
Release: 1.beta.4.fm1%{?dist}
Summary: Inspired by the Moog Sub 37, Amber 37 is a virtual analog synth with Mono and Duo modes. Connect a USB keyboard, shape two morphing oscillators with the ladder filter and sync the arpeggiator or 64-step sequencer via MIDI. Explore 64 presets and eight favorites.
License: GPL-3.0
URL: https://github.com/4t59m4f784-creator/AMBER37
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/amber37-1.0.0-beta.4-fm1.fwsc

%description
Inspired by the Moog Sub 37, Amber 37 is a virtual analog synth with Mono and Duo modes. Connect a USB keyboard, shape two morphing oscillators with the ladder filter and sync the arpeggiator or 64-step sequencer via MIDI. Explore 64 presets and eight favorites.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1.beta.4.fm1
- update to Thu Dec 31 2026-1