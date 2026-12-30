# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NCC_-_Novation_Circuit_Companion.webp

Name: fm1-NCC_-_Novation_Circuit_Companion
Version: 0.7
Release: 1%{?dist}
Summary: Turns the FM-1 into a two-part synth for the Novation Circuit Tracks: parts L and R follow MIDI 1 and 2 on split outputs, played from the Circuit's knobs. Twelve engines from DX7-style FM to Juno, CZ, acid and granular, 161 sounds, synced arp, drone and effects. Works with any MIDI keyboard too.
License: GPL-3.0
URL: https://github.com/fenderberg/fm1-nc-companion/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nccnovationcircuitcompan-0.7.fwsc

%description
Turns the FM-1 into a two-part synth for the Novation Circuit Tracks: parts L and R follow MIDI 1 and 2 on split outputs, played from the Circuit's knobs. Twelve engines from DX7-style FM to Juno, CZ, acid and granular, 161 sounds, synced arp, drone and effects. Works with any MIDI keyboard too.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7-1
- update to Wed Dec 30 2026-1