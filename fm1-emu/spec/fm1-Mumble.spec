# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Mumble.webp

Name: fm1-Mumble
Version: 0.1.1
Release: 1%{?dist}
Summary: Eight retro-game characters sing a line you type, a syllable a key, as a choir on chords, each with their own voice and a pixel face built from it. Record them into a multitrack loop that follows MIDI clock, or type and hear them speak. All synthesised, no samples.
License: GPL-3.0
URL: https://github.com/kdziamura/fm1-mumble
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mumble-0.1.1.fwsc

%description
Eight retro-game characters sing a line you type, a syllable a key, as a choir on chords, each with their own voice and a pixel face built from it. Record them into a multitrack loop that follows MIDI clock, or type and hear them speak. All synthesised, no samples.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.1-1
- update to Wed Dec 30 2026-1