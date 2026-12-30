# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DUELL.webp

Name: fm1-DUELL
Version: 1.6.2
Release: 1%{?dist}
Summary: A MULTIMORPHING bitimbral synth: two complete parts, three ways to play them together, and a morph that glides between two versions of every sound. Ten engines with wavetables, twin filters, effects and a mod matrix. Macros and MIDI presets for Circuit Tracks and MPC/Force. Velocity, aftertouch.
License: GPL-3.0
URL: https://github.com/oscillr/DUELL
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/duell-1.6.2+caff8e7a.fwsc

%description
A MULTIMORPHING bitimbral synth: two complete parts, three ways to play them together, and a morph that glides between two versions of every sound. Ten engines with wavetables, twin filters, effects and a mod matrix. Macros and MIDI presets for Circuit Tracks and MPC/Force. Velocity, aftertouch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.2-1
- update to Wed Dec 30 2026-1