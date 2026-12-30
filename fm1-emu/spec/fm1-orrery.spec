# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-orrery.webp

Name: fm1-orrery
Version: 1.6.0
Release: 1%{?dist}
Summary: A dreamy FM synth where every sound is a small solar system that moves as you play. Warm electric pianos, tape and lo-fi sounds, soft pads, basses and five drum kits. Loop four tracks, lean on a key to make the note waver, and record in stereo over USB. You can try it in the browser first.
License: GPL-3.0
URL: https://github.com/itsmikato/orrery/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orrery-1.6.0.fwsc

%description
A dreamy FM synth where every sound is a small solar system that moves as you play. Warm electric pianos, tape and lo-fi sounds, soft pads, basses and five drum kits. Loop four tracks, lean on a key to make the note waver, and record in stereo over USB. You can try it in the browser first.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.0-1
- update to Wed Dec 30 2026-1